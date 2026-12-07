---
type: Note
title: Start here for forms rollout review
generated:
  by: openai/codex
  at: '2026-12-07T18:49:54.679Z'
superbee_updated_by: openai/codex
---
Open [Forms rollout review](../views-registry/forms-rollout-review.md) and select **Milestone 2** to compare the original and replacement lineups. Filter by batch or QA status to find what can be tested, what needs staging verification, and which dependency is holding an install.

## Milestone 2 QA queue

As of December 7, all ten forms in the [proposed lineup without Key Contacts](../decisions/milestone-2-without-key-contacts.md) have matched evidence attached. The staging replay queue is empty. IV&V owns acceptance on the [QA tracker #13499](https://github.com/HHS/simpler-grants-gov/issues/13499). Mike owns any follow-up comparisons. The [Dec 2 production deployment](https://github.com/HHS/simpler-grants-gov/actions/runs/46959596376) includes all ten install PRs, and each PR links its Grantor1 test. As of the Dec 7 check, all ten QA issues are open with no review comments. Mike and Billy still need to confirm the [coverage counting rule](../receipts/milestone-2-coverage.md) with HHS before reporting the milestone as met.

- **Multiple Attachments:** [Research Plan](../forms/f797-5-0-sgg.md), [Research Training Program Plan](../forms/f798-5-0-sgg.md), [Career Development](../forms/f799-6-0-sgg.md), and [Attachments](../forms/f540-1-2-sgg.md).
- **SF-424 variants:** [R&R](../forms/f768-5-0-sgg.md), [Individual](../forms/f668-2-0-sgg.md), [Mandatory](../forms/f712-3-0-sgg.md), [R&R Multi-Project Cover](../forms/f769-4-0-sgg.md), [Short Organizational](../forms/f711-3-0-sgg.md), and [SF-424](../forms/f713-4-0-sgg.md).

Narmada also asked whether the staging answers JSON could be included for future reference in her Dec 4 Milestone 1 evidence reply. The current QA packages include both original ZIPs, the completed PDFs, and the XML comparison. Billy owns the JSON follow-up. The [authenticated form read](https://github.com/HHS/simpler-grants-gov/blob/2026.12.02-3/api/src/api/application_alpha/application_route.py#L208-L250) used by the application frontend is a candidate. Confirm the approved staging export and sharing route before adding JSON to the evidence package.

For any new replay, use the same answers and preserve both original downloads. Where filenames repeat, compare each XML field and occurrence with its distinct ZIP entry and checksum. Record any system-set or optional XML difference explicitly. Wait for uploads to finish before saving and check dates and calculated totals after reopening. PDF presentation differences are recorded on the individual issues.

Use each form record for its live status and next action. After a run, update that record with the result, evidence and next check. Move an item out of the execution queue once its QA issue has both original downloads and the comparison. If a form cannot proceed, record the specific dependency and owner in the form record and take the next ready item. Reorder here when new evidence changes readiness or milestone value. Keep [R&R Personal Data](../forms/f357-1-2-sgg.md) as a fallback until its definition and install land.

GitHub owns migration tickets, install PRs and QA tickets. Refresh the form edition from those links and update its checked date. Mark an edition ready to test after confirming the intended form in staging and an available test opportunity. Mark evidence attached after the QA ticket links the matched package, and mark accepted when IV&V confirms it. Keep missing checks visible.

The two proposed lineups share the [Milestone 1 baseline](../receipts/milestone-2-coverage.md). To record a revised proposal, add a Rollout Decision with its milestone link, the form editions it applies to and the baseline as supporting evidence. The view calculates the totals from those records.

## Additional QA replays

These installed forms need QA evidence independently of the Milestone 2 lineup. The five public staging opportunities are live. The original Training downloads, target PDFs, XSDs and 14 uploaded file hashes have been verified. Mike owns the matched staging replays. The staging Login.gov test session expired, so sign-in is the immediate prerequisite. Prefill and deferred cases stay tracked separately.

1. [EPA Key Contacts](../forms/f674-2-0-sgg.md) — Use corrected Training GRANT00869122. Check all four roles and the nine optional answers on Save and reopen.
2. [Performance Sites](../forms/f723-4-0-sgg.md) — Use Training GRANT00868558 for the two-site comparison. Record the foreign-site and individual cases separately.
3. [R&R Senior/Key Person Profile](../forms/f772-3-0-sgg.md) — Use Training GRANT00868560. Verify the PD/PI and additional person answers and the four files.
4. [R&R Senior/Key Person Profile Expanded](../forms/f774-4-0-sgg.md) — Use Training GRANT00868561. Verify the two archived files and keep any additional QA scenarios explicit.
5. [NSF Senior/Key Person Profile Expanded](../forms/f828-3-3-sgg.md) — Use Training GRANT00868562. Verify the PD/PI and additional person attachment groups and all eight file hashes.

[Key Contacts](../forms/f683-2-0-sgg.md) still needs a four-contact reference, and [NASA PI and AOR](../forms/f314-1-0-sgg.md) still needs a suitable Training reference. Use the eight rebuilt earlier packages and the ten Milestone 2 packages already attached on GitHub.

For per-form validation, use the [QA evidence guide](https://github.com/agilesix/simpler-grants-sandbox/blob/455b356a53e7a15633e907dc59577d5a0fde6f94/forms-qa/README.md) to compare staging and Grants.gov Training submissions. Keep both original downloads in the review ZIP and attach the package to the form's GitHub QA ticket. [Sandbox PR #113](https://github.com/agilesix/simpler-grants-sandbox/pull/113).

Use **Batches**, **Capabilities**, and **Forms** to review the wider rollout and its proposed groupings.
