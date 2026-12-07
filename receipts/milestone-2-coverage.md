---
type: Rollout Evidence
title: Milestone 2 targets and Milestone 1 baseline
observed_on: '2026-12-07'
origin: HHS milestone tickets and batch usage tables
result: guidance
finding: >-
  The replacement lineup reaches 10 cumulative legacy forms and approximately
  43.7% of historical form submissions. The 30% application target still needs a
  confirmed counting rule.
limits: >-
  Application shares overlap. For whole-application coverage, obtain historical
  counts grouped by exact combinations of required form editions and compare
  them with the production inventory.
source_url: 'https://github.com/HHS/simpler-grants-gov/issues/12520'
source_locator: Milestone 1 summary and Milestone 2 acceptance criteria
prior_legacy_count: 3
legacy_target: 10
prior_submission_share_pct: 29.7
application_coverage_target_pct: 30
generated:
  by: openai/codex
  at: '2026-12-07T18:41:12.550Z'
superbee_updated_by: openai/codex
---
[Milestone 1](https://github.com/HHS/simpler-grants-gov/issues/12520) · [Milestone 2](https://github.com/HHS/simpler-grants-gov/issues/12521) · [Coverage method](https://github.com/HHS/simpler-grants-gov/pull/13464)

### Application-level cross-check

The [August 2026 Forms Analysis workbook](https://docs.google.com/spreadsheets/d/19_mh1t1B7zQIwDaoV3D5srWk9_tPlvhXkCVXxht7v2E/edit?gid=788042438#gid=788042438) reports 621,077 distinct applications and 4,072,033 form submissions. The coverage, Forms, and FormDetails tabs provide counts and reference information by form edition. They do not show which required form editions occurred together on each application.

- **Legacy form count:** 3 credited in Milestone 1 plus 7 new-to-SGG editions in the replacement lineup equals 10. All ten installs in the replacement lineup are in the successful [December 2 production release](https://github.com/HHS/simpler-grants-gov/actions/runs/46959596376), and each has Grantor1 evidence in its install PR and a matched staging/Training QA ticket.
- **Form-submission estimate:** 29.7% credited in Milestone 1 plus 14.0 percentage points from the seven new editions equals approximately **43.7%**, using the same additive proxy as Milestone 1. The three existing-SGG reimplementations add no coverage to that baseline.
- **Applications containing a supported form:** SF-424 (R&R) appears on 327,726 of 621,077 applications, or **52.77%**. This is a lower bound if any eligible form counts. The existing [Performance Sites](https://github.com/HHS/simpler-grants-gov/blob/2026.12.02-3/forms/site/src/content/forms/project-performance-site-location-s.json) edition alone appears on 57.57%, illustrating how permissive this interpretation is.
- **Applications SGG can fully support:** This percentage remains unverified. If HHS requires all mandatory forms to be supported, request the count of distinct applications for each exact combination of required form editions over the same two-year period. This grouped export is sufficient to calculate coverage against the production inventory without applicant identifiers. An application-to-form-edition mapping with required flags is an alternative.

Mike and Billy should confirm with HHS whether to use the milestone's documented proxy for sign-off or a whole-application calculation. Keep the application coverage target open until that method is agreed.

[R&R catalog count](https://github.com/HHS/simpler-grants-gov/blob/main/forms/site/src/content/forms/sf424-r-r.json) · [Application denominator and overlap](https://github.com/HHS/simpler-grants-gov/pull/13464) · [Contract metric and source spreadsheet](https://github.com/HHS/simpler-grants-gov/issues/12519)
