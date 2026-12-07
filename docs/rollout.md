---
type: Note
title: Start here for forms rollout review
generated:
  by: openai/codex
  at: '2026-12-07T18:30:19.190Z'
superbee_updated_by: openai/codex
---
Open [Forms rollout review](../views-registry/forms-rollout-review.md) and select **Milestone 2** to compare the original and replacement lineups. Filter by batch or QA status to find what can be tested, what needs staging verification, and which dependency is holding an install.

## Milestone 2 QA queue

As of December 7, all ten forms in the [proposed lineup without Key Contacts](../decisions/milestone-2-without-key-contacts.md) have matched evidence attached. The staging replay queue is empty. IV&V owns acceptance on the [QA tracker #13499](https://github.com/HHS/simpler-grants-gov/issues/13499). Mike owns any follow-up comparisons. Confirm which application-coverage rule applies before reporting the milestone as met.

- **Multiple Attachments:** [Research Plan](../forms/f797-5-0-sgg.md), [Research Training Program Plan](../forms/f798-5-0-sgg.md), [Career Development](../forms/f799-6-0-sgg.md), and [Attachments](../forms/f540-1-2-sgg.md).
- **SF-424 variants:** [R&R](../forms/f768-5-0-sgg.md), [Individual](../forms/f668-2-0-sgg.md), [Mandatory](../forms/f712-3-0-sgg.md), [R&R Multi-Project Cover](../forms/f769-4-0-sgg.md), [Short Organizational](../forms/f711-3-0-sgg.md), and [SF-424](../forms/f713-4-0-sgg.md).

For any new replay, use the same answers and preserve both original downloads. Where filenames repeat, compare each XML field and occurrence with its distinct ZIP entry and checksum. Record any system-set or optional XML difference explicitly. Wait for uploads to finish before saving and check dates and calculated totals after reopening. PDF presentation differences are recorded on the individual issues.

Use each form record for its live status and next action. After a run, update that record with the result, evidence and next check. Move an item out of the execution queue once its QA issue has both original downloads and the comparison. If a form cannot proceed, record the specific dependency and owner in the form record and take the next ready item. Reorder here when new evidence changes readiness or milestone value. Keep [R&R Personal Data](../forms/f357-1-2-sgg.md) as a fallback until its definition and install land.

GitHub owns migration tickets, install PRs and QA tickets. Refresh the form edition from those links and update its checked date. Mark an edition ready to test after confirming the intended form in staging and an available test opportunity. Mark evidence attached after the QA ticket links the matched package, and mark accepted when IV&V confirms it. Keep missing checks visible.

The two proposed lineups share the [Milestone 1 baseline](../receipts/milestone-2-coverage.md). To record a revised proposal, add a Rollout Decision with its milestone link, the form editions it applies to and the baseline as supporting evidence. The view calculates the totals from those records.

For per-form validation, use the [QA evidence guide](https://github.com/agilesix/simpler-grants-sandbox/blob/455b356a53e7a15633e907dc59577d5a0fde6f94/forms-qa/README.md) to compare staging and Grants.gov Training submissions. Keep both original downloads in the review ZIP and attach the package to the form's GitHub QA ticket. [Sandbox PR #113](https://github.com/agilesix/simpler-grants-sandbox/pull/113).

Use **Batches**, **Capabilities**, and **Forms** to review the wider rollout and its proposed groupings.
