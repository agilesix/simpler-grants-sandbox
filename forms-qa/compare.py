"""Compare a form from two synthetic submissions and build its QA ZIP."""

import argparse
import base64
import io
import json
import re
import subprocess
import tempfile
from collections import Counter
from contextlib import ExitStack
from hashlib import sha1, sha256
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile

VERSION = "0.1.0"
ENVIRONMENTS = ("staging", "training")
ATT = "{http://apply.grants.gov/system/Attachments-V1.0}"
GLOBAL = "{http://apply.grants.gov/system/Global-V1.0}"
PLACEHOLDER_LOCATION = "urn:form-qa:attachment-reference"


class EvidenceError(Exception):
    pass


class Arguments(argparse.ArgumentParser):
    def error(self, message):
        print(f"error: {json.dumps(message)}")
        print('help: "Use --case <case.json> --out <evidence.zip>. See --help."')
        raise SystemExit(2)


def read_case(path):
    def require_fields(obj, label, required, optional=()):
        if not isinstance(obj, dict):
            raise EvidenceError(f"{label} must be an object.")
        missing = set(required) - obj.keys()
        unknown = obj.keys() - set(required) - set(optional)
        if missing or unknown:
            raise EvidenceError(
                f"{label} fields: missing {sorted(missing)}, unknown {sorted(unknown)}."
            )

    case = json.loads(path.read_text(encoding="utf-8"))
    require_fields(
        case,
        "Case",
        ("title", "form", "schema", *ENVIRONMENTS),
        ("pdf_contains", "attachments", "expected_differences", "notes"),
    )
    case.setdefault("notes", [])
    case.setdefault("pdf_contains", [])
    case.setdefault("attachments", [])
    case.setdefault("expected_differences", [])
    for key in ("title", "form", "schema"):
        if not isinstance(case[key], str) or not case[key].strip():
            raise EvidenceError(f"Case {key} must be a nonempty string.")
    for key in ("pdf_contains", "attachments", "expected_differences", "notes"):
        if not isinstance(case[key], list):
            raise EvidenceError(f"Case {key} must be an array.")
    if any(not isinstance(note, str) or not note.strip() for note in case["notes"]):
        raise EvidenceError("Each note must be a nonempty string.")
    for excerpt in case["pdf_contains"]:
        if not isinstance(excerpt, str) or not excerpt.strip():
            raise EvidenceError("Each expected PDF excerpt must be a nonempty string.")
    for env in ENVIRONMENTS:
        require_fields(
            case[env], env, ("submission", "xml", "pdf", "download"), ("archive",)
        )
        if any(
            not isinstance(value, str) or not value.strip()
            for value in case[env].values()
        ):
            raise EvidenceError(f"{env} fields must be nonempty strings.")
        # Check upload bytes in the download unless the provider nests another ZIP.
        case[env].setdefault("archive", case[env]["download"])
    if any(
        not isinstance(item, str) or not item.strip() for item in case["attachments"]
    ):
        raise EvidenceError("Each attachment must be a nonempty path.")
    for entry in case["expected_differences"]:
        require_fields(
            entry, "Expected difference", ("element", *ENVIRONMENTS, "reason")
        )
        if any(
            not isinstance(entry[key], str) or not entry[key].strip()
            for key in ("element", "reason")
        ):
            raise EvidenceError(
                "Expected difference element and reason must be nonempty strings."
            )
        for env in ENVIRONMENTS:
            value = entry[env]
            if value is not None and (not isinstance(value, str) or not value.strip()):
                raise EvidenceError(
                    f"Expected difference {env} must be a nonempty string or null for an absent element."
                )
        if entry["staging"] == entry["training"]:
            raise EvidenceError(
                "Expected differences must specify two different values."
            )
    return case


def load_schema(etree, path):
    """Use the local Grants.gov schema set, including imports named by URL."""

    class LocalImports(etree.Resolver):
        def resolve(self, url, public_id, context):
            parsed = urlsplit(url)
            if parsed.scheme in ("http", "https"):
                name = Path(unquote(parsed.path)).name
                return self.resolve_filename(str(path.parent / name), context)
            return None

    parser = etree.XMLParser(resolve_entities=False, no_network=True)
    parser.resolvers.add(LocalImports())
    try:
        schema = etree.parse(str(path), parser)
        if schema.docinfo.doctype:
            raise EvidenceError("The XSD must not contain a document type declaration.")
        return etree.XMLSchema(schema)
    except (OSError, etree.XMLSyntaxError, etree.XMLSchemaParseError) as error:
        raise EvidenceError(
            f"Could not load {path.name}. Check the XSD and put its imports beside it."
        ) from error


def one(elements, label):
    values = list(elements)
    if len(values) != 1:
        raise EvidenceError(f"Expected one {label}, found {len(values)}.")
    return values[0]


def load_form(etree, source, qname, schema, env):
    parser = etree.XMLParser(
        resolve_entities=False,
        no_network=True,
        remove_comments=True,
        remove_pis=True,
    )
    tree = etree.parse(str(source), parser)
    if tree.docinfo.doctype:
        raise EvidenceError(f"{env} XML must not contain a document type declaration.")
    form = one(tree.iter(qname), f"{env} target form {qname}")
    if not schema.validate(form):
        problem = schema.error_log.last_error
        where = f" at {problem.path}" if problem is not None and problem.path else ""
        raise EvidenceError(f"{env} target XML failed the configured XSD{where}.")
    form.tail = None
    return form


def compact(text):
    return " ".join(text.split())


def check_pdf(path, excerpts, env):
    pdf = path.read_bytes()
    if not pdf.startswith(b"%PDF-"):
        raise EvidenceError(f"{env} completed form is not a PDF.")
    try:
        proc = subprocess.run(
            ["pdftotext", "-layout", "-", "-"],
            input=pdf,
            capture_output=True,
            check=True,
        )
    except FileNotFoundError as error:
        raise EvidenceError(
            "Install Poppler (pdftotext) to check the completed PDFs."
        ) from error
    except subprocess.CalledProcessError as error:
        raise EvidenceError(
            f"Could not extract text from the {env} completed PDF."
        ) from error
    for index, excerpt in enumerate(excerpts, 1):
        if compact(excerpt) not in compact(proc.stdout.decode("utf-8")):
            raise EvidenceError(
                f"{env} completed PDF is missing expected excerpt {index}."
            )
    return pdf


def check_attachments(forms, case, root):
    paths = [root / path for path in case["attachments"]]
    names = Counter(path.name for path in paths)
    repeated = any(count > 1 for count in names.values())
    filenames = {env: list(form.iter(ATT + "FileName")) for env, form in forms.items()}
    for env in ENVIRONMENTS:
        if len(filenames[env]) != len(paths):
            raise EvidenceError(
                f"{env} XML has {len(filenames[env])} attachments; expected {len(paths)}."
            )

    report = []
    samples = {}
    used_members = {env: set() for env in ENVIRONMENTS}
    with ExitStack() as stack:
        archives = (
            {
                env: stack.enter_context(ZipFile(root / case[env]["archive"]))
                for env in ENVIRONMENTS
            }
            if paths
            else {}
        )
        for index, path in enumerate(paths, 1):
            contents = path.read_bytes()
            same_name = names[path.name] > 1
            sample = path.name
            if same_name:
                # Keep uploads separate in the evidence ZIP, including inputs
                # that already start with the generated position prefix.
                while sample in names or sample in samples:
                    sample = f"{index:02d}-{sample}"
            samples[sample] = contents
            row = {"input": sample}
            if repeated:
                row["source_filename"] = path.name
            row["sha256"] = sha256(contents).hexdigest()
            for env in ENVIRONMENTS:
                element = filenames[env][index - 1]
                name = element.text or ""
                expected = re.escape(path.name)
                prefix = r"(?:[0-9]+-)?" if env == "training" or same_name else ""
                pattern = prefix + expected
                if re.fullmatch(pattern, name) is None:
                    raise EvidenceError(
                        f"{env} attachment {index} has a different filename or order."
                    )
                archive = archives[env]
                candidates = []
                for info in archive.infolist():
                    filename = PurePosixPath(info.filename).name
                    # Training can also prefix the archive member with its form and field.
                    if not info.is_dir() and (
                        filename == name
                        or (env == "training" and filename.endswith("-" + name))
                    ):
                        candidates.append(info)
                member = one(candidates, f"{env} ZIP member for attachment {index}")
                if member.filename in used_members[env]:
                    raise EvidenceError(
                        f"{env} attachment {index} reuses a previously matched ZIP member."
                    )
                used_members[env].add(member.filename)
                if archive.read(member) != contents:
                    raise EvidenceError(
                        f"{env} attachment {index} bytes differ from the test input."
                    )
                checksum = one(
                    element.getparent().iterchildren(GLOBAL + "HashValue"),
                    f"{env} checksum for attachment {index}",
                )
                expected_hash = base64.b64encode(
                    sha1(contents, usedforsecurity=False).digest()
                ).decode("ascii")
                if (checksum.get(GLOBAL + "hashAlgorithm"), checksum.text) != (
                    "SHA-1",
                    expected_hash,
                ):
                    raise EvidenceError(
                        f"{env} attachment {index} XML checksum did not match."
                    )
                row[env] = name
                if repeated:
                    row[f"{env}_field"] = element.getroottree().getelementpath(element)
                    row[f"{env}_archive_member"] = member.filename
            report.append(row)
    return report, samples


def read_download(path, env):
    """Copy the provider's ZIP unchanged so reviewers see what each system returns."""
    try:
        with ZipFile(path) as archive:
            if archive.testzip() is not None:
                raise EvidenceError(f"{env} download ZIP has a corrupt member.")
    except BadZipFile as error:
        raise EvidenceError(f"{env} download is not a ZIP file.") from error
    return path.read_bytes()


def list_download(content, checked):
    """Label each file in a download, one nested ZIP deep, by what the helper checked."""
    rows = []

    def walk(archive, prefix):
        for info in archive.infolist():
            if info.is_dir():
                continue
            name = prefix + info.filename
            data = archive.read(info)
            if PurePosixPath(info.filename).suffix.lower() == ".zip" and not prefix:
                rows.append({"file": name, "checked": "Contains the files below"})
                with ZipFile(io.BytesIO(data)) as inner:
                    walk(inner, name + "/")
                continue
            rows.append(
                {"file": name, "checked": checked.get(sha256(data).hexdigest(), "")}
            )

    with ZipFile(io.BytesIO(content)) as archive:
        walk(archive, "")
    return rows


def form_signature(element):
    """Preserve qualified names, order, values and whitespace in leaf answers."""
    children = list(element)
    text = element.text or ""
    tail = element.tail or ""
    return [
        element.tag,
        sorted(element.attrib.items()),
        "" if children and not text.strip() else text,
        tail if tail.strip() else "",
        [form_signature(child) for child in children],
    ]


def compare(etree, case, root):
    schema = load_schema(etree, root / case["schema"])
    forms = {
        env: load_form(etree, root / case[env]["xml"], case["form"], schema, env)
        for env in ENVIRONMENTS
    }
    pdfs = {
        env: check_pdf(root / case[env]["pdf"], case["pdf_contains"], env)
        for env in ENVIRONMENTS
    }
    downloads = {
        env: read_download(root / case[env]["download"], env) for env in ENVIRONMENTS
    }
    attachments, samples = check_attachments(forms, case, root)

    locations = {}
    for env, form in forms.items():
        fields = [
            field
            for field in form.iter(ATT + "FileLocation")
            if ATT + "href" in field.attrib
        ]
        for field in fields:
            if not field.get(ATT + "href").strip():
                raise EvidenceError(f"{env} XML has an empty attachment location.")
            field.set(ATT + "href", PLACEHOLDER_LOCATION)
        locations[env] = len(fields)
    # Each system uses its own storage addresses, so replace them before comparing.
    # The review copies use the real submitted filenames and values.
    review_xml = {
        env: etree.tostring(form, encoding="UTF-8", xml_declaration=True)
        for env, form in forms.items()
    }

    for env, form in forms.items():
        for field, attachment in zip(
            form.iter(ATT + "FileName"), attachments, strict=True
        ):
            field.text = attachment["input"]
    for difference in case["expected_differences"]:
        omitted = None in (difference["staging"], difference["training"])
        for env, form in forms.items():
            fields = list(form.iter(difference["element"]))
            expected = difference[env]
            if expected is None:
                if fields:
                    raise EvidenceError(
                        f"{env} expected-difference element must be absent."
                    )
                continue
            field = one(fields, f"{env} expected-difference element")
            if len(field) or field.text != expected:
                raise EvidenceError(
                    f"{env} value did not match the declared expected difference."
                )
            if omitted:
                parent = field.getparent()
                if (
                    field is form or parent is None or field.attrib
                    or (field.tail or "").strip()
                ):
                    raise EvidenceError(
                        "Only an optional leaf with no attributes or trailing text can be omitted."
                    )
                parent.remove(field)
            else:
                field.text = "[expected environment difference]"
    if form_signature(forms["staging"]) != form_signature(forms["training"]):
        raise EvidenceError(
            "Target XML differs after the declared allowances. Check the matched inputs."
        )

    report = {
        "form": case["form"],
        "submissions": {env: case[env]["submission"] for env in ENVIRONMENTS},
        "xsd": Path(case["schema"]).name,
        "xsd_sha256": sha256((root / case["schema"]).read_bytes()).hexdigest(),
        "downloads": {
            env: {
                "file": Path(case[env]["download"]).name,
                "sha256": sha256(downloads[env]).hexdigest(),
            }
            for env in ENVIRONMENTS
        },
        "xml_matches": True,
        "checked_pdf_excerpts_per_environment": len(case["pdf_contains"]),
        "replaced_attachment_locations": locations,
        "attachments": attachments,
        "expected_differences": case["expected_differences"],
    }
    for env in ENVIRONMENTS:
        checked = {
            sha256((root / case[env]["xml"]).read_bytes()).hexdigest(): (
                "Application XML: the helper compares only the target form"
            ),
            sha256(
                pdfs[env]
            ).hexdigest(): "Target form PDF: the helper checks for the expected text",
        }
        for content in samples.values():
            checked[sha256(content).hexdigest()] = (
                "Upload: the helper checks its name, bytes, and hash"
            )
        report["downloads"][env]["contents"] = list_download(downloads[env], checked)
    report["notes"] = case["notes"]
    files = {"comparison.json": json.dumps(report, indent=2) + "\n"}
    for env in ENVIRONMENTS:
        files[f"{env}/form.xml"] = review_xml[env]
        files[f"{env}/form.pdf"] = pdfs[env]
        files[f"{env}/submission.zip"] = downloads[env]
    files.update({f"test-input/{name}": content for name, content in samples.items()})
    return files, report


def download_table(env, report):
    download = report["downloads"][env]
    lines = [
        f"### {env.title()}: `{download['file']}`",
        "",
        "| File | Checked |",
        "| --- | --- |",
    ]
    for row in download["contents"]:
        lines.append(f"| `{row['file']}` | {row['checked'] or 'Not compared'} |")
    return [*lines, ""]


def package(case, root, output, files, report):
    inputs = [root / case["schema"], *(root / path for path in case["attachments"])]
    for env in ENVIRONMENTS:
        inputs.extend(
            root / case[env][key] for key in ("xml", "pdf", "download", "archive")
        )
    if output.resolve() in {path.resolve() for path in inputs}:
        raise EvidenceError("Choose an output ZIP path separate from the source files.")
    if output.suffix.lower() != ".zip":
        raise EvidenceError("Give the output a .zip extension.")

    readme = [
        f"# {case['title']}",
        "",
        *(
            f"- {env.title()} submission: {case[env]['submission']}"
            for env in ENVIRONMENTS
        ),
        "",
        "Each environment folder has submission.zip, the unchanged download from that",
        "system with its application XML, form PDFs, and attachments. comparison.json",
        "records its hash. form.xml and form.pdf are the reviewed form on its own, for",
        "a side-by-side comparison.",
        "",
        "Both target XML files passed the form's XSD and matched after the differences",
        "listed in comparison.json. Each system uses its own attachment storage",
        "addresses, so form.xml replaces them with a placeholder. submission.zip has",
        "the original addresses.",
        "",
        "## What each download contains",
        "",
        "The helper compares only the form under review. The package also includes the",
        "files marked Not compared, which allows reviewers to see the full download.",
        "",
        *(line for env in ENVIRONMENTS for line in download_table(env, report)),
    ]
    if case["notes"]:
        readme += ["## Notes", "", *(f"- {note}" for note in case["notes"]), ""]
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        dir=output.parent, suffix=".zip", delete=False
    ) as handle:
        pending = Path(handle.name)
    try:
        with ZipFile(pending, "w", ZIP_DEFLATED) as bundle:
            bundle.writestr("README.md", "\n".join(readme))
            for name, content in files.items():
                bundle.writestr(name, content)
        with ZipFile(pending) as bundle:
            if bundle.testzip() is not None:
                raise EvidenceError("Could not verify the evidence ZIP.")
        pending.replace(output)
    finally:
        pending.unlink(missing_ok=True)


def main():
    parser = Arguments(description=__doc__, allow_abbrev=False)
    parser.add_argument("-v", "-V", "--version", action="version", version=VERSION)
    parser.add_argument(
        "--case", required=True, type=Path, help="Case JSON with local input paths."
    )
    parser.add_argument(
        "--out", required=True, type=Path, help="Destination for the verified QA ZIP."
    )
    args = parser.parse_args()
    try:
        from lxml import etree
    except ImportError:
        print('error: "Install the dependencies in forms-qa/requirements.txt."')
        return 1
    try:
        case = read_case(args.case)
        root = args.case.resolve().parent
        files, report = compare(etree, case, root)
        package(case, root, args.out, files, report)
    except EvidenceError as error:
        print(f"error: {json.dumps(str(error))}")
        return 1
    except (OSError, BadZipFile, ValueError, etree.XMLSyntaxError) as error:
        message = f"Could not read or write a case file ({type(error).__name__}). Check the local input and output paths."
        print(f"error: {json.dumps(message)}")
        return 1
    print("status: matched")
    print(f"archive: {json.dumps(str(args.out))}")
    print(f"attachments: {len(report['attachments'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
