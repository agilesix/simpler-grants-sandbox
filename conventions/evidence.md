---
type: Convention
title: Rollout Evidence
governs: Rollout Evidence
path: receipts/
description: A dated observation with traceable source and a bounded claim.
fields:
  required:
    - title
    - observed_on
    - origin
    - result
    - finding
    - limits
  optional:
    - source_url
    - source_locator
    - source_digest
    - prior_assessment
    - artifact_paths
    - prior_legacy_count
    - legacy_target
    - prior_submission_share_pct
    - application_coverage_target_pct
  types:
    artifact_paths: string-list
    prior_legacy_count: integer
    legacy_target: integer
    prior_submission_share_pct: number
    application_coverage_target_pct: number
  values:
    result:
      - demonstrated
      - reproduced_gap
      - candidate
      - guidance
x_recipe:
  id: forms-rollout-review
  version: 0.1.2
  of: 7
  source_digest: 'sha256:5956603a1a916a79d6104b897734cb8b1b3fae591d840c0864b82d1e03ee3b14'
  definition: 'sha256:c0bedb2e8e62c76e9ebfd08f1a24d6e1ccf57aeb9b9981e5c1339f0d8000052a'
  digest_rules: 1
generated:
  by: openai/codex
  at: '2026-12-07T14:37:36.583Z'
superbee_updated_by: openai/codex
---
# Rollout Evidence

Record the observation and its limits. A source locator and digest trace a finding to the
original artifact. A source URL may be included when authorized readers can use it independently.
