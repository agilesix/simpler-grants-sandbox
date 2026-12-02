---
type: Form Dependency
title: HUD-52768 · Exclude inactive PDFs from the agency ZIP
scope: after Save and deactivating an uploaded branch
impact: blocks_install
rationale: >-
  XML removed the reference while the actual agency ZIP retained the PDF bytes.
  Preserve any independent active reference.
generated:
  by: openai/codex
  at: '2026-12-02T20:52:39.728Z'
superbee_updated_by: openai/codex
---
[affects form](../forms/f839-4-2-sgg.md)

[requires capability](../capabilities/inactive-pdf.md)

[supported by](../receipts/inactive-pdf.md)

[supported by](../receipts/f839.md)
