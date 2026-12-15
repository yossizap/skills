---
name: cocotb-testbench
description: Create self-checking cocotb RTL tests with explicit sampling phases, independent oracles, randomized stalls and recovery checks.
---

> **Jūn zǐ cáng qì yú shēn, dài shí ér dòng** — 君子藏器于身，待时而动

Choose the sampling phase deliberately so the checker sees settled outputs for the intended cycle.

# Self-checking cocotb testbenches

Resolve cocotb and simulator versions, top, source list, parameters, clocks/reset, vendor models and the intended interface contract. Use the maintained runner and a fresh compatible build directory when changing simulator/version. Python runner APIs differ between releases.

Build an independent expected function from the specification or trusted reference. Include exact width, signedness, rounding, overflow, latency and boundary rules when specified. When characterizing an existing implementation, label observed quirks separately from requirements; matching a quirk does not establish correctness. Keep expected-value computation sufficiently independent to catch the DUT's likely mistakes.

Choose a drive/sample discipline from the actual clock and simulator timing model. Present inputs before their sampling edge (for example on the opposite edge), record the values accepted at that edge, and inspect settled outputs after the appropriate evaluation phase. `RisingEdge` alone does not imply that all sequential/combinational outputs have settled. `ReadOnly` is for observation; return to a writable phase before driving. A post-edge value of ready/valid is not automatically the handshake that just occurred. See [cocotb timing model](https://raw.githubusercontent.com/cocotb/cocotb/master/docs/source/timing_model.rst).

Combine short directed cases with seeded random traffic where useful. Exercise input gaps, prolonged and boundary-aligned backpressure, simultaneous enqueue/dequeue, reset while pending, partial final words, snapshot changes and defined error recovery. Record seeds and preserve a reproducible failing case. Use per-cycle stall monitors plus a per-transaction scoreboard to detect mutation, loss, duplication and ordering errors. Account for the consumer's contract when cut-through output precedes a late error.

Use bounded waits and a watchdog. An empty run, zero checked transactions or a completion message without comparisons is insufficient. Make assertion/test failures propagate to the process result. Report cases, seeds, checked counts, exclusions and simulator/model scope. Use multiple seeds in proportion to the change; no fixed seed count establishes completeness.
