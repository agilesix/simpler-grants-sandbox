---
type: Convention
title: Rollout Batch
governs: Rollout Batch
path: batches/
description: A current roadmap group or a proposed destination for forms.
links:
  split from: Rollout Batch
  governed by: Rollout Decision
fields:
  required:
    - title
    - placement
    - rationale
  optional:
    - issue_url
    - checked_on
    - source_member_count
    - sprint_snapshot
    - available_work
    - install_gates
    - tracker_dependencies
  values:
    placement:
      - current
      - proposed
  types:
    source_member_count: integer
x_recipe:
  id: forms-rollout-review
  version: 0.1.2
  of: 7
  source_digest: 'sha256:5956603a1a916a79d6104b897734cb8b1b3fae591d840c0864b82d1e03ee3b14'
  definition: 'sha256:6deac51d3f3b2f23e1687c87f72dc45d85bac9876f3edb6ca40a34ba0c02acaf'
  digest_rules: 1
---
# Rollout Batch

A current batch names its source issue. A proposed batch may link to the current batch it would
split from. The source member count describes the reference roadmap at observation time. The View
computes its own counts using the form editions represented in this bundle.
