---
type: Form Dependency
title: ED SF-424 Supplement · Exclude inactive PDFs from the agency ZIP
scope: after Save and deactivating an uploaded branch
impact: blocks_install
rationale: >-
  XML removed the reference while the actual agency ZIP retained the PDF bytes.
  Preserve any independent active reference.
generated:
  by: openai/codex
  at: '2026-12-02T20:52:39.410Z'
superbee_updated_by: openai/codex
---
[affects form](../forms/f813-4-0-sgg.md)

[requires capability](../capabilities/inactive-pdf.md)

[supported by](../receipts/inactive-pdf.md)

[supported by](../receipts/f813.md)
