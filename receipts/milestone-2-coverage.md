---
type: Rollout Evidence
title: Milestone 2 targets and Milestone 1 baseline
observed_on: '2026-12-07'
origin: HHS milestone tickets and batch usage tables
result: guidance
finding: >-
  Milestone 1 credits three legacy migrations and 29.7% of form submissions.
  Milestone 2 targets ten cumulative legacy migrations and 30% of applications.
limits: >-
  Two-year form-submission shares are an additive planning estimate. For
  application coverage, confirm whether an application counts when it includes
  any eligible form or only when all required forms can be submitted in SGG.
  Exact coverage needs a deidentified application-to-form-edition mapping,
  required-form flags if counting complete packages, and the same
  reporting-period denominator.
source_url: 'https://github.com/HHS/simpler-grants-gov/issues/12520'
source_locator: Milestone 1 summary and Milestone 2 acceptance criteria
prior_legacy_count: 3
legacy_target: 10
prior_submission_share_pct: 29.7
application_coverage_target_pct: 30
generated:
  by: openai/codex
  at: '2026-12-07T14:53:59.332Z'
superbee_updated_by: openai/codex
---
[Milestone 1](https://github.com/HHS/simpler-grants-gov/issues/12520) · [Milestone 2](https://github.com/HHS/simpler-grants-gov/issues/12521) · [Coverage method](https://github.com/HHS/simpler-grants-gov/pull/13464)

### Application-level cross-check

The current catalog reports 327,726 of 621,077 applications containing SF-424 (R&R), or 52.77%. If coverage means an application containing at least one qualifying form, both proposed lineups exceed 30% on this single-form lower bound once SF-424 (R&R) qualifies. A whole-application measure also needs the required forms on each application and current SGG availability for each edition. Confirm which rule applies before reporting an achieved percentage.

[R&R catalog count](https://github.com/HHS/simpler-grants-gov/blob/main/forms/site/src/content/forms/sf424-r-r.json) · [Application denominator and overlap](https://github.com/HHS/simpler-grants-gov/pull/13464) · [Contract metric and source spreadsheet](https://github.com/HHS/simpler-grants-gov/issues/12519)
