---
name: evolve-software-contracts
description: Check C/C++ library ABI compatibility or change public APIs, persisted schemas, package boundaries, streaming lifecycles, or dependency integration while keeping producers, consumers, compatibility, and installed behavior aligned. Use when a change crosses an observable contract.
---

> **Zhì zhě zhī lǜ, bì zá yú lì hài** — 智者之虑，必杂于利害

Check an old caller against the new contract and a new caller during a partial rollout.

# Evolve software contracts

When an external effect and its local record commit separately, stop between them. Specify what a retry can observe, how it reconciles an ambiguous result and which operation is safe to repeat. Test a restart at that boundary.

Name the changed contract and its owning module before editing. Trace an input
through validation, execution, serialization, consumers, and focused tests.
Keep policy with the workflow that owns it; keep storage, transport, execution,
and domain interpretation at their existing boundaries.

Choose the relevant guidance:

- [C and C++ ABI compatibility](references/check-cpp-abi.md) for existing binary consumers across library releases.
- [Persisted and public interfaces](references/interfaces.md) for schemas,
  APIs, package moves, and generated exports.
- [Streaming and asynchronous state](references/streaming.md) for queues,
  cancellation, stale completions, and lifecycle changes.
- [Dependencies and build inputs](references/dependencies.md) for pins,
  patch overlays, packaging, and cross-build integration.

Update the maintained source of the contract and affected producers/consumers
together. Change generated derivatives through their registered producer.
Check asymmetric producers and consumers independently; a successful round trip can preserve the same defect on both sides. Preserve current semantics unless the request includes a deliberate behavior or
compatibility change. Do not introduce a framework or interface hierarchy for
one implementation; add a shared abstraction when maintained consumers or a
demonstrated correctness defect justify it.

Choose an input that distinguishes the requested change from the old behavior. Exercise it through the real caller and keep a regression check. For a distributed package, install to a clean prefix and invoke the public entry point outside the checkout. Confirm which artifact the consumer loaded.

Verify the smallest observable contract and its failure behavior, then the
owning integration gate. Use the repository's test policy to determine scope.
Explain the new behavior, compatibility decision, checks run, and any unavailable
evidence. A compile or schema pass does not establish live execution.

## Publication boundary

Trace a stable operation ID across public interfaces, persisted schema and readers. Define what remains readable after interruption. Where atomic replacement is promised, validate staged data on the destination filesystem before replacement. For multiple files publish a versioned manifest last and test readers against a failed intermediate write.
