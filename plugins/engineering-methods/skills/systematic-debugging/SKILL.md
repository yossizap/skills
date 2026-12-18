---
name: systematic-debugging
description: Investigate an unexplained failure through reproduction, boundary evidence and discriminating hypotheses when a tool-specific guide alone does not resolve the cause.
---

> **Qióng zé biàn, biàn zé tōng, tōng zé jiǔ** — 穷则变，变则通，通则久

When two explanations fit the same failure, change one condition that makes their predictions diverge.

# Investigate an unexplained failure

Before blaming application code, verify the executable path and version, local help, working directory, arguments, environment and exit status. Capture stderr and confirm the output was produced by this run. Run a known-good input through the same entry point. If it fails too, isolate invocation and setup first. Compare wrapper and direct calls with identical inputs before assigning a cause.

Use the most specific available starting point. A stable revision boundary calls for `bisect-regression`, intermittent tests at one revision for `diagnose-flaky-tests`, and measured CPU dispatch or vectorization issues for `performance-patterns`.

Use the owning build/debug/tool workflow for concrete operations. This method adds structure when the cause is uncertain, multiple components interact, or repeated plausible fixes have failed. Reuse established diagnosis and evidence; stop expanding the investigation once they support a scoped correction and verification.

Reproduce the smallest meaningful failure with the actual input/runtime/configuration identity. Record the working directory, loaded module or binary, environment settings, and fixture provenance when they can change the result. State an assumption that would disprove the leading hypothesis and test it before widening the fix. Read the first relevant error and recent change context. Reduce one input dimension at a time while preserving the same failure signature. Keep a known-good control to distinguish the suspected cause from a broken harness. For intermittent behavior preserve occurrence rate, conditions and a useful failure observation; a non-reproduction is not resolution.

Trace the suspect value or state across the producer/consumer boundary. Collect a discriminating observation at that boundary rather than adding logging everywhere. Compare a working configuration or independent reference when it can separate the hypotheses. Read [root-cause tracing](root-cause-tracing.md) for a backward trace when the apparent failure originates earlier.

State one falsifiable explanation and the smallest check that distinguishes it from the next plausible cause. Make a bounded change or probe and inspect its actual result. Repeated failed fixes are a reason to revisit the model, environment or architecture; no fixed attempt count proves an architectural defect. Avoid combining unrelated changes that erase the ability to attribute the result.

When timing/readiness is involved, use [condition-based waiting](condition-based-waiting.md) for bounded observation of the actual state. A retry or added delay needs a real contract and failure outcome; it must not hide an unresolved operation or repeat an unidentified side effect.

Fix the cause where it originates. Run the regression check that exercises the failure. If the existing suite missed it, add a reproducer that fails before the fix and passes afterward.

Report the observed failure, supporting explanation, correction/check and material uncertainty. If the cause remains unknown, retain the evidence and the next discriminating test rather than presenting mitigation as a confirmed fix.
