---
name: verify-pcb-routing-evidence
description: Check routed PCB candidates for real connections, protected changes, reference continuity and native DRC after refill.
---

> **Shí shì qiú shì** — 实事求是

Trace each claimed closure to its terminals and check what the edit broke elsewhere.

# Verify a PCB routing change

1. Work on copies. Record source revisions, variant, project rules, tool build, fill policy and allowed changes. Use the installed tool help and project runner. For KiCad check `kicad-cli pcb drc --help` locally. Confirm the selected project and output path with a known board. A failed invocation gives no DRC verdict.
2. Compare authored changes before refill including pads, footprints, locks, tracks, vias, zones and net classes. Refill both copies identically, save, reload and export fresh findings. Compare per-rule locations and affected objects, including waivers and schematic parity where available.
3. Compare physical pad partitions per logical net. If A and B joined but C and D separated, report both. Count attempted, retained and fully closed nets separately. Distinguish placed joins from joins requiring staged parts and those merely sharing their net.
4. Check [return paths](references/return-path-checks.md) and assembly access independently. Show gains and losses at matching scale with layer legends. Report the shared obstruction before retrying unchanged geometry.
5. Use the [offline report](references/receipts.md) when validators produce compatible records. Otherwise present measured findings and gaps directly. A complete report does not establish signal integrity, power integrity, fabrication or release readiness.
