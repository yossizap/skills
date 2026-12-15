---
name: xlsx
description: Create, edit, analyze or repair spreadsheet workbooks and spreadsheet-ready tabular files when the deliverable is a spreadsheet.
license: Complete terms in LICENSE.txt
---

> **Wù yǒu běn mò, shì yǒu zhōng shǐ** — 物有本末，事有终始

Follow an output back to its formula and inputs, then recalculate and inspect the displayed result.

# spreadsheet workbook artifacts

Choose one implementation for the task. If the active host advertises a native artifact workflow that supports the requested operation, use it as the owner instead of stacking its instructions with this portable fallback. This skill remains available for hosts without that capability, explicit package/XML work, or a requested fallback.

Use this workflow when the deliverable is a workbook/spreadsheet. A CSV used as input to an analysis does not independently require creating one. Preserve formulas, ranges and numeric/date semantics.

For this portable implementation, read the relevant section of [the detailed spreadsheet workbook guide](references/spreadsheet-workflows.md) and its linked scripts/templates. Resource paths and commands in that guide are based at this skill's directory. Stage only the actual runtime needed; do not assume a different host's private artifact APIs exist here.

Use the user's content, audience, existing style and output requirements. Inspect the actual affected artifact for formatting, clipping and data correctness, then deliver the requested file and material limitations. Avoid producing alternate formats, a new style system or additional review reports unless the task benefits from them.
