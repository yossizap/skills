---
name: pptx
description: Create, edit, extract or review PowerPoint PPTX/POTX artifacts. Route native OpenSlides projects to openslides.
license: Complete terms in LICENSE.txt
---

> **Wén zhì bīn bīn** — 文质彬彬

Give each slide a claim and a visual that helps the audience judge it.

# PowerPoint PPTX/POTX artifacts

Choose one implementation for the task. If the active host advertises a native artifact workflow that supports the requested operation, use it as the owner instead of stacking its instructions with this portable fallback. This skill remains available for hosts without that capability, explicit package/XML work, or a requested fallback.

Native OpenSlides decks use their TSX/deck workflow; a request mentioning slides does not establish PowerPoint as the format. Preserve template, notes and editable structure where requested.

For this portable implementation, read the relevant section of [the detailed PowerPoint PPTX/POTX guide](references/powerpoint-workflows.md) and its linked scripts/templates. Resource paths and commands in that guide are based at this skill's directory. Stage only the actual runtime needed; do not assume a different host's private artifact APIs exist here.

Use the user's content, audience, existing style and output requirements. Inspect the actual affected artifact for formatting, clipping and data correctness, then deliver the requested file and material limitations. Avoid producing alternate formats, a new style system or additional review reports unless the task benefits from them.
