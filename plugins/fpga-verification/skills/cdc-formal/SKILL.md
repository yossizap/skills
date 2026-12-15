---
name: cdc-formal
description: Check CDC logical protocols with explicit asynchronous clock assumptions, reset models and scoped SymbiYosys evidence.
---

> **Zhī zhī wéi zhī zhī, bù zhī wéi bù zhī** — 知之为知之，不知为不知

State which clock and reset relationships the proof assumes. Separate logical guarantees from physical timing.

# CDC structures and formal properties

Identify each crossing's source/destination clocks and reset behavior, signal semantics and rate contract. A single-bit level, event, coherent word and asynchronous FIFO require different structures. Inspect the actual synchronizers/handshake/FIFO and implementation constraints; digital formal tools do not model analog metastability or establish MTBF.

Write a focused harness with meaningful reset/initial-state assumptions. Guard `$past` and history-dependent assertions until their history is valid. For asynchronous behavior, use the selected tool's supported multiclock/global-step model and permit the clock schedules required by the design. State any fairness or clock-progress assumption separately, especially for liveness. Tying both domains to one clock explores only a restricted schedule and cannot establish general CDC correctness. Dual-clock simulation is useful additional evidence, with its tested phase/period limits stated.

Useful properties include stable payload while a transfer is pending, correct request/ack ordering, no loss/duplication, full/empty enforcement and coherent data delivery. A source Gray pointer may change zero or one bit per source increment; a synchronized destination observation can skip several increments, so a one-bit-transition assertion there can be invalid. Account for reset and pointer wrap explicitly. Pulse delivery guarantees depend on permitted source rate and clock progress.

Inspect counterexamples for property alignment errors as well as RTL defects. Strengthen justified invariants when induction fails; do not assume away internal states merely to obtain PASS. Record whether each property is proved, bounded, covered, unknown or timed out, along with bounds, clocks, assumptions and abstractions. Choose bounds from the behavior being exercised rather than a universal FIFO depth formula.

Next-pointer FIFO flags can be correct when registered and designed without combinational self-dependence. Inspect the actual dependency graph; do not impose a mandatory lost slot or replace a correct registered-next-pointer implementation.

Use the SBY skill's [syntax reference](https://raw.githubusercontent.com/YosysHQ/sby/main/docs/source/reference.rst) when constructing a task. Preserve source, solver/tool versions, traces and implementation CDC review separately.
