---
type: Convention
title: Rollout Decision
governs: Rollout Decision
path: decisions/
description: A rollout proposal or agreed rule with its rationale and evidence.
links:
  supported by: Rollout Evidence
  applies to: Form Edition
fields:
  required:
    - title
    - decision_state
    - decided_on
    - rationale
  optional:
    - review_priority
    - milestone_url
  types:
    review_priority: integer
    milestone_url: https-url
  values:
    decision_state:
      - proposed
      - accepted
      - superseded
x_recipe:
  id: forms-rollout-review
  version: 0.1.2
  of: 7
  source_digest: 'sha256:5956603a1a916a79d6104b897734cb8b1b3fae591d840c0864b82d1e03ee3b14'
  definition: 'sha256:f4a6c32daa3be334a132ee44819aa4fee72323ede77f3a29eba09b486d12a168'
  digest_rules: 1
generated:
  by: openai/codex
  at: '2026-12-07T14:37:35.445Z'
superbee_updated_by: openai/codex
---
# Rollout Decision

Promote a recommendation to accepted only when the decision is recorded. Preserve source issue
placement independently of proposed grouping.
