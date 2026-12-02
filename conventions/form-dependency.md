---
type: Convention
title: Form Dependency
governs: Form Dependency
path: dependencies/
description: What one capability means for one exact form and applicant path.
links:
  affects form: Form Edition
  requires capability: Rollout Capability
  supported by: Rollout Evidence
fields:
  required:
    - title
    - impact
    - scope
    - rationale
  values:
    impact:
      - blocks_definition
      - blocks_install
      - conditional
      - follow_up
      - unverified
x_recipe:
  id: forms-rollout-review
  version: 0.1.2
  of: 7
  source_digest: 'sha256:5956603a1a916a79d6104b897734cb8b1b3fae591d840c0864b82d1e03ee3b14'
  definition: 'sha256:a4a83da3411d788acae1934bae6acd9add57880a8a1dfc9c7940304cbea7a7c1'
  digest_rules: 1
---
# Form Dependency

Use one form and one capability link per record. The impact describes the recorded scope.
A conditional dependency applies outside the default scope that the View counts. A hard blocker
stays open until the capability is verified on the target.
