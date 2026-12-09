import base64
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from hashlib import sha1, sha256
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "project-abstract"


class CompareEvidenceTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.case = shutil.copytree(EXAMPLE, self.root / "case") / "case.json"
        self.output = self.root / "result.zip"

    def run_helper(self):
        return subprocess.run(
            [
                sys.executable,
                str(ROOT / "compare.py"),
                "--case",
                str(self.case),
                "--out",
                str(self.output),
            ],
            check=False,
            capture_output=True,
            text=True,
        )

    def replace_training(self, before, after):
        document = self.case.parent / "training.xml"
        original = document.read_text()
        self.assertIn(before, original)
        document.write_text(original.replace(before, after))

    def test_matches_and_publishes_target_and_downloads(self):
        result = self.run_helper()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        with ZipFile(self.output) as bundle:
            self.assertEqual(
                set(bundle.namelist()),
                {
                    "README.md",
                    "comparison.json",
                    "staging/form.xml",
                    "staging/form.pdf",
                    "training/form.xml",
                    "training/form.pdf",
                    "staging/submission.zip",
                    "training/submission.zip",
                    "test-input/sample-abstract.pdf",
                },
            )
            report = json.loads(bundle.read("comparison.json"))
            self.assertTrue(report["xml_matches"])
            self.assertEqual(len(report["attachments"]), 1)
            self.assertEqual(
                report["attachments"][0]["training"], "123-sample-abstract.pdf"
            )
            review_xml = bundle.read("training/form.xml")
            self.assertIn(b"urn:form-qa:attachment-reference", review_xml)
            self.assertNotIn(b"training.example.invalid", review_xml)
            self.assertNotIn(b"Example cover", review_xml)
            self.assertIn(b"123-sample-abstract.pdf", review_xml)

    def test_copies_each_download_unchanged(self):
        result = self.run_helper()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        with ZipFile(self.output) as bundle:
            report = json.loads(bundle.read("comparison.json"))
            for env in ("staging", "training"):
                original = (self.case.parent / f"{env}-download.zip").read_bytes()
                self.assertEqual(bundle.read(f"{env}/submission.zip"), original)
                self.assertEqual(
                    report["downloads"][env]["sha256"], sha256(original).hexdigest()
                )

    def test_readme_lists_download_contents_and_notes(self):
        manifest = json.loads(self.case.read_text())
        manifest["notes"] = ["Training also includes a cover form."]
        self.case.write_text(json.dumps(manifest))
        with ZipFile(self.case.parent / "training-download.zip", "a") as archive:
            archive.writestr("Form SF424_4_0-V4.0.pdf", b"%PDF- cover form")
        result = self.run_helper()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        with ZipFile(self.output) as bundle:
            readme = bundle.read("README.md").decode()
            report = json.loads(bundle.read("comparison.json"))
        self.assertIn("| `Form SF424_4_0-V4.0.pdf` | Not compared |", readme)
        self.assertIn(
            "| `fixture-envelope.xml` | Application XML: the helper compares only the target form |",
            readme,
        )
        self.assertIn("- Training also includes a cover form.", readme)
        self.assertEqual(report["notes"], manifest["notes"])

    def test_rejects_download_that_is_not_a_zip(self):
        (self.case.parent / "staging-download.zip").write_bytes(b"not a zip")
        result = self.run_helper()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("staging download is not a ZIP file", result.stdout)
        self.assertFalse(self.output.exists())

    def test_detects_value_difference_even_when_both_documents_validate(self):
        self.replace_training("application/pdf", "text/plain")
        result = self.run_helper()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("Target XML differs", result.stdout)
        self.assertFalse(self.output.exists())

    def test_rejects_invalid_edition_and_preserves_previous_zip(self):
        self.assertEqual(self.run_helper().returncode, 0)
        previous = self.output.read_bytes()
        self.replace_training('FormVersion="1.2"', 'FormVersion="1.1"')
        result = self.run_helper()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("failed the configured XSD", result.stdout)
        self.assertEqual(previous, self.output.read_bytes())

    def test_rejects_changed_upload_bytes(self):
        archive = self.case.parent / "training-download.zip"
        with ZipFile(archive, "w") as bundle:
            bundle.writestr("attachments/123-sample-abstract.pdf", b"different input")
        result = self.run_helper()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("bytes differ", result.stdout)
        self.assertFalse(self.output.exists())

    def test_repeated_uploads_keep_each_field_and_member(self):
        manifest = json.loads(self.case.read_text())
        first_name = "sample-abstract.pdf"
        first = (self.case.parent / first_name).read_bytes()
        second = b"Another synthetic upload"
        second_dir = self.case.parent / "second"
        second_dir.mkdir()
        (second_dir / first_name).write_bytes(second)
        manifest["attachments"] = [first_name, f"second/{first_name}"]
        self.case.write_text(json.dumps(manifest))
        schema = self.case.parent / "example.xsd"
        schema.write_text(schema.read_text().replace(
            'name="AttachedFile" type="att:Attachment"',
            'name="AttachedFile" type="att:Attachment" maxOccurs="2"',
        ))
        documents = {}
        for env, prefix in (("staging", ""), ("training", "123-")):
            document = self.case.parent / f"{env}.xml"
            source = document.read_text()
            _, tail = source.split("<pa:AttachedFile>", 1)
            xml = tail.split("</pa:AttachedFile>", 1)[0]
            first_member = prefix + first_name
            second_member = "2-" + first_name
            first_checksum = base64.b64encode(sha1(first, usedforsecurity=False).digest())
            second_checksum = base64.b64encode(sha1(second, usedforsecurity=False).digest())
            second_field = xml.replace(first_member, second_member).replace(
                first_checksum.decode(), second_checksum.decode()
            )
            document.write_text(source.replace(
                "</pa:AttachedFile>",
                f"</pa:AttachedFile><pa:AttachedFile>{second_field}</pa:AttachedFile>",
            ))
            with ZipFile(self.case.parent / f"{env}-download.zip", "w") as archive:
                archive.writestr(f"uploads/{first_member}", first)
                archive.writestr(f"uploads/{second_member}", second)
            documents[env] = document

        result = self.run_helper()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        with ZipFile(self.output) as bundle:
            report = json.loads(bundle.read("comparison.json"))
            a, b = report["attachments"]
            self.assertEqual(bundle.read(f"test-input/{a['input']}"), first)
            self.assertEqual(bundle.read(f"test-input/{b['input']}"), second)
            self.assertNotEqual(a["staging_field"], b["staging_field"])
            self.assertEqual(b["staging_archive_member"], f"uploads/2-{first_name}")
        previous = self.output.read_bytes()

        staging = documents["staging"]
        original = staging.read_text()
        staging.write_text(original.replace(">2-sample-abstract.pdf<", ">sample-abstract.pdf<"))
        result = self.run_helper()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("reuses a previously matched ZIP member", result.stdout)
        self.assertEqual(self.output.read_bytes(), previous)

        staging.write_text(original.replace(second_checksum.decode(), first_checksum.decode()))
        result = self.run_helper()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("XML checksum did not match", result.stdout)
        self.assertEqual(self.output.read_bytes(), previous)

    def test_absent_expected_element_requires_the_other_sides_exact_value(self):
        schema = self.case.parent / "synthetic-attachments.xsd"
        schema.write_text(schema.read_text().replace(
            'name="MimeType" type="xs:string"',
            'name="MimeType" type="xs:string" minOccurs="0"',
        ))
        document = self.case.parent / "training.xml"
        self.replace_training("<att:MimeType>application/pdf</att:MimeType>", "")
        without_element = document.read_text()

        result = self.run_helper()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("Target XML differs", result.stdout)

        manifest = json.loads(self.case.read_text())
        declaration = {
            "element": "{http://apply.grants.gov/system/Attachments-V1.0}MimeType",
            "staging": "application/pdf",
            "training": None,
            "reason": "Training omits the optional MIME type in this example.",
        }
        manifest["expected_differences"] = [declaration]
        self.case.write_text(json.dumps(manifest))
        result = self.run_helper()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        with ZipFile(self.output) as bundle:
            report = json.loads(bundle.read("comparison.json"))
            self.assertEqual(report["expected_differences"], [declaration])
            self.assertIn(b"MimeType", bundle.read("staging/form.xml"))
            self.assertNotIn(b"MimeType", bundle.read("training/form.xml"))

        self.replace_training("</att:FileName>", "</att:FileName><att:MimeType/>")
        result = self.run_helper()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("must be absent", result.stdout)

        document.write_text(without_element)
        declaration["staging"] = "text/html"
        self.case.write_text(json.dumps(manifest))
        result = self.run_helper()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("did not match the declared", result.stdout)

    def test_exact_expected_difference_does_not_hide_a_different_value(self):
        self.replace_training("application/pdf", "text/plain")
        manifest = json.loads(self.case.read_text())
        manifest["expected_differences"] = [
            {
                "element": "{http://apply.grants.gov/system/Attachments-V1.0}MimeType",
                "staging": "application/pdf",
                "training": "text/plain",
                "reason": "Synthetic test of an explicitly declared marker.",
            }
        ]
        self.case.write_text(json.dumps(manifest))
        result = self.run_helper()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.replace_training("text/plain", "text/html")
        result = self.run_helper()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("did not match the declared", result.stdout)


if __name__ == "__main__":
    unittest.main()
