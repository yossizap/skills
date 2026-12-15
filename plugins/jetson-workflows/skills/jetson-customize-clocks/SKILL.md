---
name: jetson-customize-clocks
description: Change Jetson BSP clock policy at image-build time using the exact SoC/SKU source and verified DTB or boot-policy outputs.
---

> **Tīng qí yán ér guān qí xíng** — 听其言而观其行

Follow the exact SKU policy into the boot artifact and check which settings actually took effect.

# Jetson image clock-policy changes

Use for an explicitly requested BSP/image clock policy change. Establish exact SoC/SKU, source BSP/L4T release, board configuration and maintained image build. Live performance tuning or an nvpmodel mode change is a different workflow.

Trace how that build selects BPMP DTB, device-tree overlays and boot policy. Selection can be dynamic by SKU/FAB; a static filename assignment may not be the effective input. Read matching source/vendor authority before selecting node/property names. Orin/Thor instructions do not automatically apply to TX2/Xavier.

Preserve a baseline and make the smallest replayable source/overlay change. Recompile/decompile and inspect the actual selected output. Clock ceilings can be constrained by firmware and the active power mode; changing one layer does not establish the effective runtime limit. Do not invent a writable silicon limit or bypass hardware ratings.

See [clock-policy evidence](references/clock-policy-evidence.md). Qualify the resulting artifact and effective readback under the existing deployment procedure only when hardware work is requested. Report image/source identity, policy change, build evidence and untested runtime effects. No flashing or global host clock change is implied by importing this skill.
