---
type: Note
title: Start here for forms rollout review
generated:
  by: openai/codex
  at: '2026-12-08T18:56:16.173Z'
superbee_updated_by: openai/codex
---
Open [Forms rollout review](../views-registry/forms-rollout-review.md) and select **Milestones**. Choose **Milestone 2** to compare the original and replacement lineups, or **Milestone 3 · Sprint 7.9** to compare the proposed lineup and fallback. Filter by batch or QA status to find what can be tested, what needs staging verification, and which dependency is holding an install.

**SF-424 follow-up:** Mike approved [#13727](https://github.com/HHS/simpler-grants-gov/pull/13727), [#13732](https://github.com/HHS/simpler-grants-gov/pull/13732) and [#13733](https://github.com/HHS/simpler-grants-gov/pull/13733). Billy owns the merge. Mike can refresh the staging evidence once the stack deploys. The [research questionnaire drafts](../batches/13337.md) are the other work Mike can prepare now.

## Sprint 7.8 closeout plan · December 8

Finish the batches already in progress before opening more. Changes to shared helpers have caused rework across dependent branches, and full end-to-end runs take about 40 minutes. Review shared changes in stack order and use focused checks before full runs.

| Order | Owner | Next step | Done when |
| --- | --- | --- | --- |
| 1 | Mike reviews, Billy owns the stack | Review the SF-424 follow-up in HHS in order: [#13727](https://github.com/HHS/simpler-grants-gov/pull/13727) fills Short item 8 from item 7 and updates revision fields, [#13732](https://github.com/HHS/simpler-grants-gov/pull/13732) changes State behavior, and [#13733](https://github.com/HHS/simpler-grants-gov/pull/13733) fixes coded-choice wording. | Feedback is resolved and the follow-up ships. Dec 8 is the target for merge, with Dec 9 as the production window discussed. |
| 2 | Mike | After the follow-up is merged **and deployed to staging**, replay the affected SF-424 cases and refresh their existing QA tickets. Use the already validated Training originals and replay the same answers. Include targeted checks for the behaviors changed by the stack. | Existing QA tickets link fresh staging originals, completed PDFs, and matched XML evidence. The evidence still needs IV&V acceptance. |
| 3 | Mike | Polish the four-form research questionnaire draft stack. The [definition draft](https://github.com/HHS/simpler-grants-gov/pull/13543) is rebased. Verify the draft installs [#13544](https://github.com/HHS/simpler-grants-gov/pull/13544), [#13545](https://github.com/HHS/simpler-grants-gov/pull/13545), [#13546](https://github.com/HHS/simpler-grants-gov/pull/13546), and [#13612](https://github.com/HHS/simpler-grants-gov/pull/13612). Keep the review stack in draft. | Four reviewable definitions and installs, with the three deferred forms and their reasons visible on the [batch](../batches/13337.md). |
| By Fri, Dec 11 | Mike and Billy | Review the [Sprint 7.9 proposal](../decisions/milestone-3-sprint-7-9-recommended.md) together. Confirm the baseline eligibility and timing of Cover Page dependencies. | A ranked set for Sprint 7.9 with dependencies and a stated coverage method. [Coverage milestone](https://github.com/HHS/simpler-grants-gov/issues/12522) |

### Batches to close

- **Research questionnaires:** Mike owns the draft work above. Keep Fellowship, Cover Page Supplement, and Human Subjects visible on the batch with their specific gates.
- **Disclosures, Agency Supplements, SF-424B/D assurances:** Billy's [fixed XML elements](https://github.com/HHS/simpler-grants-gov/pull/13728) and [parity harness](https://github.com/HHS/simpler-grants-gov/pull/13730) PRs are the shared base. Check the current fork stacks before setting review order. [Disclosures draft](https://github.com/agilesix/simpler-grants-gov/pull/102) · [Agency Supplements stack](https://github.com/agilesix/simpler-grants-gov/pull/122) · [Assurances stack](https://github.com/agilesix/simpler-grants-gov/pull/131).
- **Attestations:** Billy has definitions and draft installs on the fork. Check the per-form gates before treating the batch as ready. [Definitions](https://github.com/agilesix/simpler-grants-gov/pull/78) · [Stack tip](https://github.com/agilesix/simpler-grants-gov/pull/112).
- **Key Contacts and People:** All seven install PRs are merged and the manual-entry comparisons are attached. Relevant IV&V handoff still depends on cross-form prefill. Billy owns the shared prefill work. Once it lands, verify that cover answers carry through to the dependent forms. The shared prefill capability also gates parts of other batches above. [Batch](../batches/13332.md).

Billy estimated the closeout could reach roughly 29 new forms and 55–60% coverage. Use those figures for planning until the edition-level counts and coverage method are checked. GitHub lists Jan 5 as the end of Sprint 7.9. [Coverage milestone](https://github.com/HHS/simpler-grants-gov/issues/12522)

### Usability testing

Scope the form-maintenance usability tests in Sprint 7.8. Building out the test workflow alongside the coverage work in Sprint 7.9 was discussed as a provisional follow-up. The milestone needs three usability tests. Participant capacity is the constraint. An internal pilot can validate the script while IV&V or other HHS participants are being lined up. Nava capacity is uncertain. [Usability milestone](https://github.com/HHS/simpler-grants-gov/issues/12525)

Use the Form Library PR preview as the starting point. The simplest feedback option to test is opening the corresponding GitHub PR with the relevant preview section link, or offering the link to copy. Reviewers would use GitHub to post their own comments. Question-level navigation still needs scoping. Include the existing parity cleanup ticket in the readiness discussion. [Parity cleanup](https://github.com/HHS/simpler-grants-gov/issues/13580)

## Sprint 7.9 proposal

[25 legacy forms by batch](sprint-7-9-form-roster.md) lists the exact proposed roster with install status, edition, ticket, PR, new or existing status, and historical submission share.

Start by finishing the four research draft installs and PHS Assignment Request. Prepare R&R Budget and PHS 398 Modular Budget in parallel, confirm when the Cover Page prerequisites will land, and advance the three agency installs already on the fork. The [recommended lineup](../decisions/milestone-3-sprint-7-9-recommended.md) links the exact form editions. The [fallback](../decisions/milestone-3-sprint-7-9-subaward-fallback.md) swaps Cover Page for the five-year R&R Subaward if its import or native-entry route is ready first.

The view calculates the projected legacy count and share of historical form submissions from the [production baseline](../receipts/milestone-3-production-baseline.md) and the selected lineup. Confirm whether all installed People editions qualify before committing the plan, and verify the whole-application coverage requirement separately. [Milestone criteria](https://github.com/HHS/simpler-grants-gov/issues/12522)

## Milestone 2 QA queue

The December 8 sync aligned on **SF-424 variants plus Multiple Attachments** as the working Milestone 2 lineup. All ten installs were in the [Dec 2 production deployment](https://github.com/HHS/simpler-grants-gov/actions/runs/46959596376), and the December 7 evidence remains available. The remaining work is to land the SF-424 follow-up and refresh the affected staging comparisons. The four attachment comparisons are already attached. IV&V owns acceptance. Mike and Billy still need to confirm HHS's [coverage counting rule](../receipts/milestone-2-coverage.md) before reporting the milestone as met. [Working lineup](../decisions/milestone-2-without-key-contacts.md) · [QA tracker #13499](https://github.com/HHS/simpler-grants-gov/issues/13499).

- **Multiple Attachments:** [Research Plan](../forms/f797-5-0-sgg.md), [Research Training Program Plan](../forms/f798-5-0-sgg.md), [Career Development](../forms/f799-6-0-sgg.md), and [Attachments](../forms/f540-1-2-sgg.md).
- **SF-424 variants:** [R&R](../forms/f768-5-0-sgg.md), [Individual](../forms/f668-2-0-sgg.md), [Mandatory](../forms/f712-3-0-sgg.md), [R&R Multi-Project Cover](../forms/f769-4-0-sgg.md), [Short Organizational](../forms/f711-3-0-sgg.md), and [SF-424](../forms/f713-4-0-sgg.md).

Billy sent the updated Milestone 1 evidence to Narmada on December 7. The staging answers JSON is still a follow-up that Billy owns. Nava asked to defer API or submission-package changes until the grantor API is agreed. Billy is checking access for a staging database export. Keep that follow-up separate from the existing ZIP, PDF and XML evidence.

For any new replay, use the same answers and preserve both original downloads. Where filenames repeat, compare each XML field and occurrence with its distinct ZIP entry and checksum. Record any system-set or optional XML difference explicitly. Wait for uploads to finish before saving and check dates and calculated totals after reopening. PDF presentation differences are recorded on the individual issues.

Use each form record for its live status and next action. After a run, update that record with the result, evidence and next check. Move an item out of the execution queue once its QA issue has both original downloads and the comparison. If a form cannot proceed, record the specific dependency and owner in the form record and take the next ready item. Reorder here when new evidence changes readiness or milestone value. Keep [R&R Personal Data](../forms/f357-1-2-sgg.md) as a fallback until its definition and install land.

GitHub owns migration tickets, install PRs and QA tickets. Refresh the form edition from those links and update its checked date. Mark an edition ready to test after confirming the intended form in staging and an available test opportunity. Mark evidence attached after the QA ticket links the matched package, and mark accepted when IV&V confirms it. Keep missing checks visible.

The two proposed lineups share the [Milestone 1 baseline](../receipts/milestone-2-coverage.md). To record a revised proposal, add a Rollout Decision with its milestone link, the form editions it applies to and the baseline as supporting evidence. The view calculates the totals from those records.

## Additional QA replays

All seven additional staging replays finished December 7. Their QA tickets have both original downloads, completed PDFs, and the XML comparison. IV&V acceptance is pending. These cases are independent of the Milestone 2 lineup.

| Form | QA ticket | Staging | Training |
| --- | --- | --- | --- |
| [EPA Key Contacts](../forms/f674-2-0-sgg.md) | [#13493](https://github.com/HHS/simpler-grants-gov/issues/13493) | `GRANT80029778` | `GRANT00869122` |
| [Project/Performance Site Locations](../forms/f723-4-0-sgg.md) | [#13497](https://github.com/HHS/simpler-grants-gov/issues/13497) | `GRANT80029779` | `GRANT00868558` |
| [R&R Senior/Key Person Profile](../forms/f772-3-0-sgg.md) | [#13494](https://github.com/HHS/simpler-grants-gov/issues/13494) | `GRANT80029780` | `GRANT00868560` |
| [R&R Senior/Key Person Profile (Expanded)](../forms/f774-4-0-sgg.md) | [#13495](https://github.com/HHS/simpler-grants-gov/issues/13495) | `GRANT80029781` | `GRANT00868561` |
| [NSF Senior/Key Person Profile (Expanded)](../forms/f828-3-3-sgg.md) | [#13496](https://github.com/HHS/simpler-grants-gov/issues/13496) | `GRANT80029782` | `GRANT00868562` |
| [Key Contacts](../forms/f683-2-0-sgg.md) | [#13492](https://github.com/HHS/simpler-grants-gov/issues/13492) | `GRANT80029784` | `GRANT00873396` |
| [NASA PI and AOR](../forms/f314-1-0-sgg.md) | [#13498](https://github.com/HHS/simpler-grants-gov/issues/13498) | `GRANT80029785` | `GRANT00873396` |

EPA's empty Save showed no issues. A missing first name in a partially filled contact showed the expected required-field error. Performance Sites passed the XSD with unchecked Individual values omitted in staging and recorded as No in Training. The two-site replay used U.S. organizational sites. Some staging PDF headers or footers overlap text at page breaks. Use the XML to verify values there.

All 25 QA tickets under the [IV&V tracker](https://github.com/HHS/simpler-grants-gov/issues/13499) now link evidence ZIPs. That December 7 evidence queue is complete. See the Sprint 7.8 plan above for the SF-424 refresh on the next staging deployment. Key Contacts and NASA PI and AOR share one validated [Training submission](https://trainingapply.grants.gov/apply/jsf/workspace/workspace.faces?workspaceId=WS00079882), which was compared independently against each form's staging XML. IV&V owns acceptance.

For per-form validation, use the [QA evidence guide](https://github.com/agilesix/simpler-grants-sandbox/blob/455b356a53e7a15633e907dc59577d5a0fde6f94/forms-qa/README.md) to compare staging and Grants.gov Training submissions. Keep both original downloads in the review ZIP and attach the package to the form's GitHub QA ticket. [Sandbox PR #113](https://github.com/agilesix/simpler-grants-sandbox/pull/113).

Use **Batches**, **Capabilities**, and **Forms** to review the wider rollout and its proposed groupings.
