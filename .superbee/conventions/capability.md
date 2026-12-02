---
type: Convention
title: Rollout Capability
governs: Rollout Capability
path: capabilities/
description: A shareable feature or fix that can serve multiple form editions.
links:
  tested in: Rollout Evidence
fields:
  required:
    - title
    - repository
    - delivery_state
    - issue_action
    - next_check
  optional:
    - issue_url
    - issue_state
    - checked_on
    - owner
    - reference_urls
  types:
    reference_urls: https-url-list
  values:
    delivery_state:
      - local_candidate
      - open_issue
      - in_pr
      - merged
      - verified
      - unknown
    issue_action:
      - reuse_issue
      - draft_issue
      - investigate
    issue_state:
      - open
      - closed
x_recipe:
  id: forms-rollout-review
  version: 0.1.2
  of: 7
  source_digest: 'sha256:5956603a1a916a79d6104b897734cb8b1b3fae591d840c0864b82d1e03ee3b14'
  definition: 'sha256:67032e36a9a95a1d2fa2f03265e82d0e84a7beca0afa1aede090ffd0675d0486'
  digest_rules: 1
---
# Rollout Capability

A verified capability has been exercised on the delivery target. A merged change still needs that
verification. GitHub issue state is a separate observed fact. Never infer delivery or verification
from a closed issue.
