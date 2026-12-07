---
type: Convention
title: Form Edition
governs: Form Edition
path: forms/
description: An exact Grants.gov form edition scoped to one delivery target.
links:
  current batch: Rollout Batch
  proposed batch: Rollout Batch
  tested in: Rollout Evidence
  imports edition: Form Edition
link_descriptions:
  imports edition: >-
    An exact child edition whose completed contents this wrapper imports in the
    same delivery target.
fields:
  required:
    - title
    - form_id
    - edition
    - target
    - source_url
    - issue_url
    - definition_state
    - install_state
    - scope
    - next_check
  optional:
    - move_reason
    - dependency_review
    - edition_scope
    - migration_class
    - submission_share_pct
    - qa_state
    - qa_issue_url
    - install_pr_url
    - definition_pr_url
    - checked_on
  values:
    dependency_review:
      - needs_review
      - reviewed
    edition_scope:
      - historical
      - confirm_target
    definition_state:
      - local_candidate
      - in_review
      - merged
      - unknown
    install_state:
      - local_candidate
      - in_review
      - installed
      - unknown
    migration_class:
      - new_to_sgg
      - existing_sgg
    qa_state:
      - needs_install
      - verify_staging
      - ready_to_test
      - evidence_attached
      - accepted
  descriptions:
    dependency_review: >-
      Record each known gate even when review is incomplete. An omitted review
      is pending.
  value_descriptions:
    dependency_review:
      needs_review: Review of dependencies in the recorded package scope is incomplete.
      reviewed: >-
        Dependencies for the recorded package scope were reviewed. Installation
        can still require QA.
  types:
    submission_share_pct: number
    qa_issue_url: https-url
    install_pr_url: https-url
    definition_pr_url: https-url
    checked_on: date
x_recipe:
  id: forms-rollout-review
  version: 0.1.2
  of: 7
  source_digest: 'sha256:5956603a1a916a79d6104b897734cb8b1b3fae591d840c0864b82d1e03ee3b14'
  definition: 'sha256:ec26c4fc30330ecebe813b16b3ff761f1694685372f0f4c9872b4bc7b2022832'
  digest_rules: 1
generated:
  by: openai/codex
  at: '2026-12-07T14:37:35.155Z'
superbee_updated_by: openai/codex
---
# Form Edition

The identity is official form ID, exact edition and target. The current batch comes from the
roadmap snapshot. The proposed batch is a review proposal. Use exactly one link of each type.
The scope names the applicant or package path the recommendation covers. Local evidence and
installation state are recorded independently.
