---
type: Rollout Evidence
title: Milestone 3 production baseline
observed_on: '2026-12-08'
origin: 'December 2 SGG production release, API registry and historical form catalog'
result: demonstrated
finding: >-
  The production inventory represents 14 legacy editions and 2,104,693 of
  4,072,033 historical form submissions.
limits: >-
  Registration establishes a planning baseline. Per-form evidence and IV&V
  acceptance determine qualification. Whole-application coverage requires counts
  of the required form combinations.
source_url: 'https://github.com/HHS/simpler-grants-gov/actions/runs/46959596376'
source_locator: December 2 production release and catalog pinned at 5420f739
prior_legacy_count: 14
legacy_target: 25
prior_submission_share_pct: 51.68654085072493
application_coverage_target_pct: 80
generated:
  by: openai/codex
  at: '2026-12-08T18:35:14.393Z'
superbee_updated_by: openai/codex
---
## What counts

The inventory combines the 20 forms SGG already supported at the start of Quad 7 and 14 new legacy editions in the [December 2 production release](https://github.com/HHS/simpler-grants-gov/actions/runs/46959596376). It credits each form ID once. Use the [pinned form catalog](https://github.com/HHS/simpler-grants-gov/tree/5420f739054953feac46565055b57a329b0e6ec8/forms/site/src/content/forms) for historical counts. Its 105 rows sum to 4,072,033 form submissions, including 7,606 submissions across six rows without a form ID. The separate application denominator is 621,077. The [coverage method](https://github.com/HHS/simpler-grants-gov/pull/13464) distinguishes the two measures.

- Pre-migration form IDs · F238, F240, F241, F255, F276, F408, F530, F539, F540, F541, F542, F543, F591, F670, F674, F683, F711, F713, F723, F773.
- Newly registered legacy IDs · F267, F306, F308, F314, F668, F712, F768, F769, F772, F774, F797, F798, F799, F828.

## What still needs confirmation

The four installed People editions (F314, F772, F774 and F828) contribute to this production baseline. Confirm they qualify for [Milestone 3](https://github.com/HHS/simpler-grants-gov/issues/12522) before reporting the milestone as met. If those editions do not qualify, the recommended lineup projects 21 legacy forms and 75.81% of historical form submissions as of December 8.
