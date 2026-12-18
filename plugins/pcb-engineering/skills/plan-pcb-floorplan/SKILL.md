---
name: plan-pcb-floorplan
description: Plan PCB placement, trial routing, fixed anchors, stackup and route corridors before moving components or when routing stalls.
---

> **Fán shì yù zé lì, bù yù zé fèi** — 凡事豫则立，不豫则废

Reserve the route and its return before committing a block to a position.

# Plan placement and routing corridors

1. Open a copy of the native project. Record the variant, stack, outline, mounting and interface datums, locks and allowed edits. Separate placeholders from placed parts. Locate power loops, clocks, returns, heat paths and service envelopes.
2. Identify the shared obstruction. Compare the current layout with a corridor change or a whole cell move. When both are feasible, compare them on the same constraints. Keep feedback and local bypass paths with their owners.
3. Measure the narrowest usable cross section after courtyards, keepouts and edge rules. Budget actual trace widths, gaps, escape vias and reference transitions. A corridor that fits a straight bundle may fail at the turn. Test the tightest escape on a reversible native copy.
4. Report each alternative's limiting location, signed margin, displaced copper and distinct terminal pairs demonstrated. Deduplicate overlapping opportunities. Count predicted connections separately from routed ones. If blocked, identify the smallest constraint change worth testing and how to restore the baseline.

## Trial routing

Use the project's native route editor or existing offline runner. Start with the constrained escape, high-current loops and reference transitions. Reserve pair spacing and tuning room from project rules before filling ordinary signals. Compare the same endpoints in each layout. If fanout blocks a bus, try a different escape order before moving the entire block.

For an external router, round-trip a copy without edits first. Check units, origin, layer mapping, net classes, keepouts and locked copper on import. Use a fresh output directory per attempt. If the control changes a protected feature, fix the exchange path before comparing routing strategies. Refill and check the trial in native CAD with `verify-pcb-routing-evidence`.
