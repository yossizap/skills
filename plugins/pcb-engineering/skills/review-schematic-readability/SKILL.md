---
name: review-schematic-readability
description: Improve circuit schematic readability or audit a redraw for electrical equivalence across sheets, pins and variants.
---

> **Wén zhì bīn bīn** — 文质彬彬

Make the circuit traceable from pin to pin and prove the redraw preserved the connections.

# Redraw and review a schematic

1. Freeze the root schematic, hierarchy, libraries, variants and ERC settings. Export baseline connectivity and complete sheets locally. A PDF supports visual review only. Use a local reference sheet if available.
2. Trace a difficult group from numbered source pins through protection, translation or filtering to its load. Keep bias, decoupling, termination and feedback by their owner. Use native wires, junctions and the library connection grid. Label remote endpoints explicitly. Preserve sheet and title identifiers.
3. Compare full pages and matching crops at intended print size in color and grayscale. Look for ambiguous crossings, text strikes and clutter moved beyond the edited group. Check branches by following them in both directions.
4. Reload the root. Compare sets of connected sheet-instance, reference and pin tuples independent of generated net IDs. Separately compare named nets, pin and no-connect states, unit and pad mapping, BOM, variants and individual ERC findings. Review untouched regions. A renamed global label can change another sheet while ERC stays clean.
5. Deliver the editable candidate, plots and separate visual and electrical findings. If plot order differs, rerender an unchanged control with identical settings and inspect overlapping strokes before attributing a tool fault.

For a requirement that names a part, pin, supply or interface, use [source-to-pin review](references/source-to-pin-traceability.md). It adds an independent source check to the baseline comparison and keeps part identity, ratings and physical qualification explicit.
