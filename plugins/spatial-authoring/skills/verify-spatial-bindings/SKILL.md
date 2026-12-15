---
name: verify-spatial-bindings
description: Verify 3D assembly transforms, connector fit, picking, labels and routed interactions against shared datums and state, including Blender-derived assets.
---

> **Tīng qí yán ér guān qí xíng** — 听其言而观其行

Exercise the binding in the running scene and check which object responds in world space.

# Verify spatial bindings

Trace a visible component, its selectable target and its label to the same occurrence identity, composed parent transform and accepted state revision. Fix the shared owner when they disagree rather than applying separate screen-space offsets.

## Check the interaction contract

- Distinguish model-template geometry from instance identity and placement. Validate nested rotations and noncentral origins with an asymmetric fixture; symmetric cubes can hide axis mistakes.
- Bind physical endpoints only to verified locators. Keep a logical endpoint selectable through a clear fallback when its physical opening is unknown; do not fabricate a physical hit target.
- Check mating orientation, roll, plug shoulder, strain relief and first flexible bend clearance. Socket pitch alone cannot establish cable fit.
- Preserve occupied connector identities and placements when panel population changes. Reject an invalid shrink while retaining the previously accepted assembly state.
- Separate route intent, derived curve and physical length datum. State whether length is fixed, slack is a design choice, or measurement is unknown. A bounded search finding no route is not proof of infeasibility.
- Verify pointer and keyboard selection, occluded targets, invalid input recovery, save/reload and the displayed accepted state. Use the same source revision for mesh, pick targets and labels.

Read [spatial contracts](references/spatial-contracts.md) for the evidence to retain. Report a reproducible trigger and visible consequence for each defect; distinguish geometric fit evidence from visual plausibility.
