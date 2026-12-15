---
name: fpga-timing-closure
description: Diagnose FPGA timing failures and evaluate RTL, pipeline or constraint changes using actual setup, hold and clock-coverage reports.
---

> **Jiàn wēi zhī zhù** — 见微知著

Check that the constraint describes a real path before optimizing the logic that missed timing.

# FPGA timing closure

Identify actual tool/part, source, clock relationships, I/O constraints, timing exceptions and implementation stage. Inspect worst paths and distributions by clock/path group: setup and hold, logic versus route delay, fanout, placement/congestion and unconstrained endpoints. Derive a change from the reported path; fixed LUT-depth, routing-percentage or frequency thresholds are heuristics, not universal diagnoses.

For a deep cone, evaluate pipelining, arithmetic decomposition, fanout reduction or placement changes. Preserve data/valid/sideband alignment and transaction ordering across stalls, resets and parallel paths. Added latency may require a public contract change. Retest throughput, burst handling and bit-exact output as applicable.

A rarely written configuration register still requires single-cycle timing if the destination captures it on the next edge. Use a multicycle exception only when the actual enable/capture protocol guarantees the extra cycles and the corresponding setup/hold relationship has been checked. Verify endpoint selection and exception coverage in the tool reports. A false path requires a justified timing relationship and appropriate crossing structure; it is not a timing repair.

Use out-of-context synthesis for early estimates with representative constraints, then integrate and inspect routed results. Per-core and full-system reports answer different questions; keep both when coupling matters. Cascaded combinational ready paths may need a skid buffer or register slice, preserving flow control semantics.

Compare baseline/candidate with matched constraints and tool settings. Report WNS/TNS, hold, failing endpoints, resource/latency effects and relevant warnings. Negative slack at one target is not a characterized Fmax. Synthesis estimates do not establish routed closure or physical correctness.
