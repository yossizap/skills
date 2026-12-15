---
name: openslides
description: Create, edit, review or export native OpenSlides Studio presentations using .openslides.zip or deck.json with slides/*.tsx. Use pptx for ordinary PowerPoint artifacts.
---

> **Cí dá ér yǐ yǐ** — 辞达而已矣

Give each slide one claim and check the rendered deck for clipped evidence or unreadable labels.

# OpenSlides

## When to use

Create or change a native OpenSlides Studio deck, its TSX slides, notes, media or exported presentation.

## Prerequisites

Use the actual OpenSlides Studio version or the project's maintained local deployment. Read the [retained agent index](references/llms.txt) and [slide dialect](references/llms/dialect.md) before writing TSX. Consult the [operations](references/llms/ops.md) or [agent workflow](references/llms/agents.md) when that interface is available. The reference inventory records source URLs, retrieval date and digests. Match a deployed runtime to its applicable documentation when the snapshot differs.

## Workflow

For an existing deck inspect deck.json, slide sources, assets, notes and build instructions. Edit the maintained source. If a generator owns the slides, change it and rebuild. Preserve stable element IDs, established typography, media and transitions where the requested change permits.

Plan a clear point for each slide and choose a suitable presentation kit from the local index. Kits include board updates, investor pitches, conference talks, training, product launches, sales decks, case studies and periodic reports. Use the amount of structure the audience and task need.

Render changed slides at presentation size. Inspect text bounds, collisions, charts and media. Check motion and navigation in the actual browser runtime. Export the requested format and inspect that output as well as the native source. Keep a native editable deck when requested.

Use the owning project's build and export commands. For an online deployment or a newer feature, the [publisher index](https://openslides.dev/studio/llms.txt) and [public source](https://gitlab.com/open-slides/openslides) provide discovery. Core documentation and ten kits are retained locally for offline consultation.

## Expected output

Deliver the requested native deck and exports, the source/runtime identity used, and the checks performed on the actual presentation path.

## Limitations

PDF, video and PowerPoint exports preserve different portions of native interactivity. Report any unverified media, transitions or export behavior. A retained skill and its documentation require a compatible authoring/rendering runtime to execute those checks.
