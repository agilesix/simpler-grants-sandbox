# Build a form QA evidence package

Use this workflow to compare the same synthetic test case in Simpler.Grants.gov
staging and Grants.gov Training. A completed package goes on the individual
form's QA ticket. [Project Abstract](https://github.com/HHS/simpler-grants-gov/issues/13479)
is the worked review example.

## Try the offline example

Requires Python 3.10 or newer and Poppler's `pdftotext` on PATH.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r forms-qa/requirements.txt
python forms-qa/compare.py \
  --case forms-qa/examples/project-abstract/case.json \
  --out /tmp/project-abstract-example.zip
unzip -l /tmp/project-abstract-example.zip
```

The example uses synthetic XML, PDFs, ZIPs, and a small example
schema. It demonstrates the workflow without credentials or network access.
For a real QA comparison, use the original Grants.gov XSD for the form edition.

## Prepare a case for another form

1. Match the synthetic answers, covers, edition and test uploads. Start from
   the exact submissions if they already exist. The
   [Training skill](grants-gov-training-submission/SKILL.md) covers finding
   a package, completing an approved test submission and retrieving its
   outputs. Retrieve the paired staging output. Use the completed target PDF
   and submitted XML from each submission.
2. Copy the [example case JSON](examples/project-abstract/case.json) into a
   local evidence directory outside this checkout. Set `form` to the target XML name in
   `{namespace}element` notation. The XML inputs can be the application
   envelope or the extracted form. Keep the original downloads intact.
   Set `schema` to the published form XSD. Put URL-named XSD imports next to
   it with their published filenames, or keep a local schema set with valid
   relative imports. The helper resolves these locally.
3. Set each environment's `submission`, `xml`, `pdf`, and `download`. Paths are
   relative to the case JSON, and absolute paths also work. `download` is the
   submission ZIP exactly as each system returned it. For attachments, list the
   original synthetic input files in the target XML's order. The helper finds
   the submitted file bytes in `download`. If the provider wraps the files in
   another ZIP, extract it and set that environment's `archive` to the inner
   ZIP. Choose one or two `pdf_contains` excerpts that demonstrate the
   intended answer or filename. An empty list checks that both PDFs can be read.
4. Run the command above with the new case path and output filename. Read
   `comparison.json` and the two PDFs. On the QA ticket, link both submissions,
   attach the review ZIP and link the two PDFs individually. Call out
   expected differences and any remaining coverage gaps. Track the ticket in
   [the forms QA tracker](https://github.com/HHS/simpler-grants-gov/issues/13499).

### What the comparison checks

The helper selects exactly one target form from each XML input and validates
both against the supplied XSD. It compares qualified element and attribute
names, order and text. It checks declared upload names and order, ZIP bytes
and XML checksums. If uploads share a filename, list each source file separately
in XML order. The helper accepts a numeric collision prefix for those repeated
names and checks that each XML field has its own matching ZIP member. The report
records which field and member matched each input. Training can prefix any upload
filename. Archive verification covers the listed uploads. PDF evidence covers the requested excerpts and warrants
visual inspection when layout matters.

The review ZIP contains the target PDFs, target XML, test uploads, a README,
and a JSON report. It also has each system's unchanged submission ZIP
(`staging/submission.zip` and `training/submission.zip`), which allows
reviewers to see the full download: envelope XML, attachments, and PDF. It
labels the declared submissions and records the XSD filename and hash plus each
download's hash. Each system uses its own attachment storage addresses, so
`form.xml` replaces them with a placeholder before the comparison. The
submission ZIPs have the original addresses and every form in the application.
Its README lists every file in each download, one nested ZIP deep, and marks
the files the helper compared. Add a `notes` array to the case JSON to explain
why a download has other files, such as a required cover form.
The helper works with local inputs and uses the submission labels you provide.
Review the files for synthetic data and approved content before publishing.

If a verified environment-specific value differs, declare the exact values
and why in the case JSON. Use a JSON `null` when one system omits the element.
For an omission, the helper checks that the element is absent on that side, and
that the other side has exactly one plain leaf with the declared text. The target
XML in the package still shows the original difference. The report records the
declared values or absence.

```json
"expected_differences": [
  {
    "element": "{namespace}FundingOpportunityNumber",
    "staging": "STAGING-OPP",
    "training": "TRAINING-OPP",
    "reason": "These two opportunities use different identifiers."
  },
  {
    "element": "{namespace}OptionalFlag",
    "staging": null,
    "training": "false",
    "reason": "Training writes the default and staging omits the unset flag."
  }
]
```

The command reports an error and exits nonzero when either schema rejects the
target, an expected PDF excerpt or attachment is missing, or the XML differs
beyond the recorded allowances. A failed comparison leaves any existing
output ZIP intact. Tests run with `python -m unittest discover -s forms-qa/tests`.
