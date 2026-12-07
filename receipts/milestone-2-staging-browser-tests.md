---
type: Rollout Evidence
title: Staging browser checks for the ten-form alternative
observed_on: '2026-12-07'
origin: 'Dec 4 GitHub Actions Playwright report, staging Chrome'
result: demonstrated
finding: >-
  18 targeted Chrome cases passed across all ten forms. Nine forms passed a
  submission and print-view check. Generated Attachments passed the
  fill-and-save check.
limits: >-
  The automated cases use their own fixtures. The IV&V handoff still needs the
  same answers as the Training case and the original staging ZIP for each form.
source_url: 'https://github.com/HHS/simpler-grants-gov/actions/runs/47442405823'
generated:
  by: openai/codex
  at: '2026-12-07T15:03:27.091Z'
superbee_updated_by: openai/codex
---
The staging Playwright report names each generated form. The Chrome results below passed, and each form has a matching Grants.gov Training case ready to replay.

| Form | Staging paths that passed | Source |
| --- | --- | --- |
| PHS 398 Research Plan | Submit and view the completed form (2) | [Test source](https://github.com/HHS/simpler-grants-gov/blob/c799bebf7405b43257c7e8bd8e16fb46064ad8f3/frontend/tests/e2e/apply/submission/specs/submission-printview-phs-research-plan.spec.ts) |
| PHS 398 Research Training Program Plan | Submit and view the completed form (2) | [Test source](https://github.com/HHS/simpler-grants-gov/blob/c799bebf7405b43257c7e8bd8e16fb46064ad8f3/frontend/tests/e2e/apply/submission/specs/submission-printview-phs-research-training.spec.ts) |
| PHS 398 Career Development Award Supplemental Form | Submit and view the completed form (2) | [Test source](https://github.com/HHS/simpler-grants-gov/blob/c799bebf7405b43257c7e8bd8e16fb46064ad8f3/frontend/tests/e2e/apply/submission/specs/submission-printview-phs-career-development.spec.ts) |
| Attachments | Open, fill and save (1) | [Test source](https://github.com/HHS/simpler-grants-gov/blob/c799bebf7405b43257c7e8bd8e16fb46064ad8f3/frontend/tests/e2e/apply/forms/happy-path/specs/happy-path-attachments.spec.ts) |
| Application for Federal Domestic Assistance- Individual | Submit and view the completed form (1) | [Test source](https://github.com/HHS/simpler-grants-gov/blob/c799bebf7405b43257c7e8bd8e16fb46064ad8f3/frontend/tests/e2e/apply/submission/specs/submission-printview-sf424-individual.spec.ts) |
| Application for Federal Domestic Assistance-Short Organizational | Submit and view the completed form (2) | [Test source](https://github.com/HHS/simpler-grants-gov/blob/c799bebf7405b43257c7e8bd8e16fb46064ad8f3/frontend/tests/e2e/apply/submission/specs/submission-printview-sf424short.spec.ts) |
| SF424 Mandatory Form | Submit and view the completed form (2) | [Test source](https://github.com/HHS/simpler-grants-gov/blob/c799bebf7405b43257c7e8bd8e16fb46064ad8f3/frontend/tests/e2e/apply/submission/specs/submission-printview-sf424-mandatory.spec.ts) |
| Application for Federal Assistance (SF-424) | Submit and view the completed form (2) | [Test source](https://github.com/HHS/simpler-grants-gov/blob/c799bebf7405b43257c7e8bd8e16fb46064ad8f3/frontend/tests/e2e/apply/submission/specs/submission-printview-sf424.spec.ts) |
| SF424 (R & R) | Submit and view the completed form (2) | [Test source](https://github.com/HHS/simpler-grants-gov/blob/c799bebf7405b43257c7e8bd8e16fb46064ad8f3/frontend/tests/e2e/apply/submission/specs/submission-printview-sf424-r-r.spec.ts) |
| SF-424 R&R Multi-Project Cover | Submit and view the completed form (2) | [Test source](https://github.com/HHS/simpler-grants-gov/blob/c799bebf7405b43257c7e8bd8e16fb46064ad8f3/frontend/tests/e2e/apply/submission/specs/submission-printview-sf424-r-r-multi-project-cover.spec.ts) |
