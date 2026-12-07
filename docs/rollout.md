---
type: Note
title: Start here for forms rollout review
generated:
  by: openai/codex
  at: '2026-12-07T17:44:59.653Z'
superbee_updated_by: openai/codex
---
Open [Forms rollout review](../views-registry/forms-rollout-review.md) and select **Milestone 2** to compare the original and replacement lineups. Filter by batch or QA status to find what can be tested, what needs staging verification, and which dependency is holding an install.

## Milestone 2 QA queue

The next staging replay is waiting for Mike to sign in to the staging Login.gov test account (Dec 7). The Training originals are available.

Mike owns the matched staging and Training comparisons. Work down the ranked list for the [proposed lineup without Key Contacts](../decisions/milestone-2-without-key-contacts.md).

1. [PHS 398 Career Development](../forms/f799-6-0-sgg.md) — finish the next attachment-heavy legacy form using the verified 20-file Training case.
2. [SF-424 (R&R)](../forms/f768-5-0-sgg.md) — exercise the legacy form with the largest effect on the coverage calculation.
3. [SF-424 Individual](../forms/f668-2-0-sgg.md) — replay the verified case with no target attachments.
4. [SF-424 Mandatory](../forms/f712-3-0-sgg.md) — replay the verified three-file legacy case.
5. [SF-424 R&R Multi-Project Cover](../forms/f769-4-0-sgg.md) — replay the remaining legacy cover.
6. [Attachments](../forms/f540-1-2-sgg.md) — finish the multiple-attachment batch and verify the staging submission path.
7. [SF-424 Short Organizational](../forms/f711-3-0-sgg.md) — use the verified case with separate contacts.
8. [SF-424](../forms/f713-4-0-sgg.md) — finish the existing-form comparisons with the verified five-file case.

[Research Plan](../forms/f797-5-0-sgg.md) and [Research Training Program Plan](../forms/f798-5-0-sgg.md) have matched evidence attached and are awaiting IV&V.

Use each form record for its live status and next action. After a run, update that record with the result, evidence and next check. Move an item out of the execution queue once its QA issue has both original downloads and the comparison. If a form cannot proceed, record the specific dependency and owner in the form record and take the next ready item. Reorder here when new evidence changes readiness or milestone value. Keep [R&R Personal Data](../forms/f357-1-2-sgg.md) as a fallback until its definition and install land.

GitHub owns migration tickets, install PRs and QA tickets. Refresh the form edition from those links and update its checked date. Mark an edition ready to test after confirming the intended form in staging and an available test opportunity. Mark evidence attached after the QA ticket links the matched package, and mark accepted when IV&V confirms it. Keep missing checks visible.

The two proposed lineups share the [Milestone 1 baseline](../receipts/milestone-2-coverage.md). To record a revised proposal, add a Rollout Decision with its milestone link, the form editions it applies to and the baseline as supporting evidence. The view calculates the totals from those records.

For per-form validation, use the [QA evidence guide](https://github.com/agilesix/simpler-grants-sandbox/blob/455b356a53e7a15633e907dc59577d5a0fde6f94/forms-qa/README.md) to compare staging and Grants.gov Training submissions. Keep both original downloads in the review ZIP and attach the package to the form's GitHub QA ticket. [Sandbox PR #113](https://github.com/agilesix/simpler-grants-sandbox/pull/113).

Use **Batches**, **Capabilities**, and **Forms** to review the wider rollout and its proposed groupings.
