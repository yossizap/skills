---
name: review-pcb-mechanical-fit
description: Check PCB mounting, connector mating, service motion and worst-case XY or Z clearance against part drawings and enclosure datums.
---

> **Jiàn wēi zhī zhù** — 见微知著

Check the narrowest point through the entire motion, including the path between clear endpoints.

# Review PCB mechanical fit

1. Match the ordered part, mate, retention hardware and populated variant to local drawings. Align units, origin, axes, face and handedness. Cross-check two asymmetric landmarks and the board normal to catch a mirrored model. Flag generic STEP substitutes.
2. Check holes, locators, terminal tails, overhang and both faces against board thickness and installed hardware. Sweep the actual insertion and removal sequence including cable bend, driver rotation, fastener engagement and strain relief. Test a mid-stroke obstruction as a negative control.
3. For each limiting surface report datum, direction, nominal gap, closing tolerances and required reserve. For independent bounded offsets, subtract each worst closing displacement once. A 0.6 mm gap with 0.2 and 0.3 mm closing offsets and a 0.2 mm reserve misses by 0.1 mm. Resolve shared datums before summing.
4. Keep same-scale views with the limiting pose and variant. Mark missing dimensions or unresolved contact unknown. Specify the drawing or dry fit needed to resolve it. A clear shell alone says nothing about retention or service access.
