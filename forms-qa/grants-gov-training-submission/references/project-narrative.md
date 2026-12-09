# Worked example: Project Narrative Attachment v1.2

**Question to test:** Does Training preserve both the required narrative and the optional supplement in their original order?

1. Open the [Project Narrative Training opportunity](https://training.grants.gov/search-results-detail/154306?showPackages=1). Package `PKG00135843` was used for the November 16, 2026 run. Check that it is still open and lists SF-424 v4.0 and Project Narrative Attachment v1.2 (FID 539). Give a new workspace its own filing name if repeating the run.
2. Reuse or complete a synthetic SF-424 v4.0 cover. For a new test, a suitable project title is “Project Narrative attachment check,” with Avery Example as the test representative and zero funding. Use the approved case's cover values when comparing with another environment.
3. Add [pna-01-project-narrative.pdf](../assets/pna-01-project-narrative.pdf) as the required narrative and [pna-02-supplement.pdf](../assets/pna-02-supplement.pdf) as the optional supplement. Check, save and reopen. Both filenames should still be there.
4. Follow the certification, package check and submission steps in [the skill](../SKILL.md). The earlier run reached **Validated** with tracking number `GRANT00870758`. Use that number only to identify the earlier evidence.
5. In the original submitted XML, locate the Project Narrative form and verify the required file appears first and the supplement second. In the archived files, compare SHA-256 digests against the table below. The earlier completed form PDF printed only the required filename, even though both files were present in XML and in the ZIP.

| File | SHA-256 of the supplied PDF |
| --- | --- |
| pna-01-project-narrative.pdf | `d85d859ed965cda68d4e854e5957a5f60b23187a6cb02035dc9b89be81934302` |
| pna-02-supplement.pdf | `41218a6dac1999fb87a98819391a67d868ac56adfb27d2359ab8daa8273639cf` |

## Starting packages for other forms

These packages were used for specific editions in November 2026. Confirm availability and required forms on the package page on the day of the run.

| Training package | Required cover | Examples exercised |
| --- | --- | --- |
| [PKG00135953](https://training.grants.gov/search-results-detail/154356?showPackages=1) | SF-424 v4.0 | EPA Key Contacts v2.0, Performance Sites v4.0, Project Abstract v1.2 |
| [PKG00123740](https://training.grants.gov/search-results-detail/147934?showPackages=1) | SF-424 R&R v5.0 | R&R Senior/Key Person v3.0, R&R Expanded v4.0, NSF Expanded v3.3, NSF Suggested Reviewers v1.1 |
| [PKG00137787](https://training.grants.gov/search-results-detail/155231?showPackages=1) | SF-424 Individual v2.0 | Key Contacts v2.0 |

For a profile form, use a distinct, identifiable file in each person's attachment slot. A generic PDF exercises file handling. Use the agency-required document type when testing a content requirement such as SciENcv. For a free-text form, put distinguishable synthetic answers in each target field so transposed or truncated answers are visible in the completed PDF and XML.
