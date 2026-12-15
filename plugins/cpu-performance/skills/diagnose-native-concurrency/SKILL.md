---
name: diagnose-native-concurrency
description: Diagnose a native application's data races, deadlocks, thread stalls, lock contention, scheduling delay, or poor scaling using timing and thread-state evidence.
---

> **Zhī suǒ xiān hòu, zé jìn dào yǐ** — 知所先后，则近道矣

Follow each waiter to the event it needs and the thread able to produce it. Check for a cycle.

# Diagnose native concurrency

When the requested evidence is a debugger attachment, core or backtrace, start with `debug-native-process`. Continue here if the evidence points to a synchronization or scheduling question.

For inconsistent results or a suspected data race, build a separate supported target with Clang `-fsanitize=thread -g -O1` at compilation and `-fsanitize=thread` when linking through the compiler driver. Reproduce the same workload. Match both access stacks to the shared object, identify the missing ordering guarantee and recheck under the same instrumentation. A clean run covers only observed interleavings. Keep instrumented timings out of performance comparisons.

For a hang, take repeated all-thread stack snapshots. Map each waiter to its required resource and owner, then check for a stable cycle. A missing producer or a lost notification can also halt progress without a cycle.

Establish the slow operation, expected latency or throughput, build, workload, thread count, and whether the symptom is a stall or scaling loss. Preserve a reproducible baseline and timestamps. Start with an existing trace or profile when it covers the interval. Use [linux-perf](../linux-perf/SKILL.md) for CPU sampling and counters; use [analyze-system-traces](../analyze-system-traces/SKILL.md) for a trace whose format or timeline needs exploration.

1. Locate one representative slow interval and identify the critical thread and its task. Compare elapsed time with on-CPU time. High on-CPU time calls for hotspot sampling; off-CPU time calls for thread-state and wakeup evidence.
2. For each significant gap, distinguish runnable but waiting for CPU, sleeping by design, blocked on I/O, and waiting for a lock or condition. In a Perfetto trace, inspect `thread_state` and `sched` for the same trace thread (`utid`); join thread and process identity before interpreting names. Treat `blocked_function` and `waker_utid` as leads, not proof of lock ownership.
3. Follow the waiter to the thread that wakes or holds the resource when the trace exposes that relationship. Correlate a lock wait with a lock-owner stack, annotated critical section, or contention event. A long wait may include time when the owner is descheduled, so separate lock hold time from owner CPU time.
4. For scaling, compare the same work at two or more thread counts. Record wall time, useful work, CPU utilization, runnable delay, lock wait, and queue depth where available. Check for serialization, oversubscription, work imbalance, false sharing, and I/O bottlenecks only where evidence points.
5. Change the smallest supported cause, then repeat the same workload and compare distributions, not a single best run. Check correctness and contention regressions.

Example: a worker spends 18 ms off-CPU while the queue lock is held. The owner's trace shows 2 ms on-CPU and 16 ms runnable delay. Report the lock wait and owner scheduling delay separately; shortening the critical section alone has not been shown to remove the full stall.

Report the reproducer, measured interval, thread identities, wait state, causal evidence, and change result. If no owner or stack is captured, label the contention hypothesis unverified and name the specific missing signal. Sampling can miss short events; tracing can perturb timing.
