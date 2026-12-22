---
name: run-reproducible-benchmark
description: Design, run, review, or optimize a reproducible software or embedded workload benchmark, including correctness, matched A/B comparisons, agent evaluations, end-to-end cost, tails, energy, and honest target claims. Use for performance and capacity evidence.
---

> **Shì mò míng yú yǒu xiào, lùn mò dìng yú yǒu zhèng** — 事莫明于有效，论莫定于有证

Decide what counts as a win before measuring. Match the workload, check correctness and keep the paired results.

# Run a reproducible benchmark

This workflow owns performance-experiment design and acquisition, including matched workload execution. For substantive inference over collected measurements, use statistical-analysis; for review of an existing numerical conclusion, use validate-data. An existing-data review does not require rerunning a benchmark, and an ordinary benchmark does not automatically require every analysis workflow.


For a plan or review, describe or assess the experiment without launching it.
Start with the operational question, existing runner, correctness contract, and
the exact evidence class sought. Reproduce a working reference before profiling
or optimization. A faster incorrect result cannot support a performance win.

Before measurement, declare the baseline/candidate axis, useful-work metric,
workload, stop conditions, warmup, repetitions/order, and acceptance policy.
For exploratory characterization, label results descriptive; do not invent a
promotion gate after observing them. Reuse the maintained manifest and runner
instead of creating a second orchestration layer.

For agent evaluations, use [agent-evaluations.md](references/agent-evaluations.md)
for matched task schedules, skill-exposure controls, records, and scoring.

Read [measurement.md](references/measurement.md) for identity, noise, raw
observations, comparison, and evidence limits. Add only the relevant branch:

- [kernels.md](references/kernels.md): CPU/SIMD, GPU, compiler output, or
  emulator optimization.
- [service-workloads.md](references/service-workloads.md): parsers/streaming,
  LLM inference, audio codecs, or sustained capacity.
- [power.md](references/power.md): power, energy, resource floors, and thermal
  control. Use the owning hardware workflow for physical actions.

Verify that the runner exercises the selected default, fallback, or explicit runtime path; a forced mode cannot characterize a different public default. Bind results to exact source and dirty-state capture, binary, toolchain, effective
options, input/asset hashes, runtime, target, and instrumentation mode. A build,
container, CPU quota, host proxy, or emulator rate must keep its actual evidence
label; it does not become target-device performance.

For optimization, identify the measured hot owner, make a bounded change,
check reference parity, then compare matched complete workloads. Assembly and
profilers explain a mechanism; retain an optimization only when the intended
end-to-end benefit meets the declared decision policy. Keep the simpler version
when the operational gain is unsupported.

Report all outcomes, including invalid/noisy and failed samples, correctness,
coverage, distributions, and remaining limits. Evidence-bundle integrity and
descriptive statistics are separate from application qualification or promotion.

## Publish a replayable comparison

Save the planned case matrix, revision, model identity, inference settings, raw replies and grader version. Keep one record per model, condition, case and repetition. Regrade offline into JSON and Markdown from the same paired records. Show counts by model, skill and defined difficulty, including gains, losses, invalid replies, blocked runs and missing cells. Include observed tokens, elapsed time and cost only with a known basis. Compare historical runs only when workload and scoring agree. For partial results report the matched denominator beside the plan. If exporting an interactive plot, keep the exact table and test the detached HTML offline.
