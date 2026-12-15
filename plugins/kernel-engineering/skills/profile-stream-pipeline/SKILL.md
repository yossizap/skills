---
name: profile-stream-pipeline
description: Diagnose throughput or latency loss across producer, queue, CPU worker, CUDA stage or output sink using Tracy, Linux perf, Callgrind/Cachegrind or KCachegrind reports.
---

> **Zì xì shì dà zhě bù jìn, zì dà shì xì zhě bù míng** — 自细视大者不尽，自大视细者不明

Compare end-to-end delay with stage timings for the same item. Include time spent waiting in queues.

# Profile stream pipeline

## When to use

A queue, worker, device or sink may explain a measured pipeline bottleneck.

## Prerequisites

A representative input, completed-work counter, correctness oracle and the repository’s trace-capable build.

## Workflow

Start with the production build, representative input, completed-work counter and correctness oracle. On the diagnostic build instrument coarse batch boundaries first. Capture enqueue, dequeue, queue depth, CPU preparation, device transfer/launch, completion and sink wait where they exist. Attribute the measured limit to the stage whose service rate, queue growth, or wait accounts for completed-work throughput and latency. A busy stage is not automatically the bottleneck if another stage sets the delivered rate. Distinguish a saturated worker from one waiting for input. Ensure event timestamps use comparable clock domains before attributing an interval across them.

Use bounded sampling in hot loops. Confirm that adding zones or buffering the trace has not changed which stage saturates. Keep the capture, build identity and input together. Test a single hypothesis, then measure the matched release binaries with tracing disabled. Report production tail latency, sustained throughput and drops or gaps as applicable. Use the repository's own Tracy capture recipe, or its installed device profiler when the question concerns GPU execution.

## Expected output

Retain the trace, stage attribution, tested hypothesis and matched release-build comparison.

## Limitations

Trace instrumentation can shift the bottleneck. Compare final throughput and tails with tracing disabled.

## References

Read [sources and offline references](references/sources.md) for the applicable architecture, standard or API.

For Tracy, perf sampling or hardware counters, Valgrind Callgrind/Cachegrind and KCachegrind report inspection, read [profiler selection](references/profilers.md). Choose the profiler by whether the question concerns waiting, on-CPU work, a real hardware event or simulated instruction cost.
