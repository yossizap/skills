---
name: optimize-embedded-cuda
description: Optimize an existing CUDA workload on a Jetson or comparable embedded GPU under latency, throughput, power or memory constraints.
---

> **Liàng rù wéi chū** — 量入为出

Measure sustained throughput and memory use under the deployed power and thermal limits.

# Optimize embedded cuda

## When to use

An existing GPU workload misses a latency, throughput, memory or sustained power target.

## Prerequisites

A working reference, target access, the deployed BSP/toolkit identity and a compatible profiler or timing harness.

## Workflow

Identify board, GPU architecture, BSP, CUDA/compiler, build option, compiled architectures, and actual dispatch path. Verify that the measured mode matches the public default or label an explicit override. Reproduce the CPU reference and a warmed GPU baseline. Use the owner's signal, codec or token oracle. For stateful work check reset, consecutive batches and the final partial batch. Isolate mismatches before timing.

Profile host preparation, queue wait, transfers or unified-memory movement, launch, device execution and synchronization. Time completed work at the caller as well as the kernel. Vary active signals, channels or batch size through the production range, including batch one. A hybrid path may win below the measured GPU crossover.

Change one measured bottleneck. Inspect registers, local memory, occupancy and generated SASS if they explain it. Retest precision, end-to-end throughput and deadline tails over sustained load with clocks, power mode and temperature recorded. Keep TX2 and Orin results separate. Use only profilers supported by the installed BSP. Route a memory/synchronization symptom to NVIDIA Compute Sanitizer when present; recorded traces and the matching legacy device tools are alternatives on older stacks.

See the offline Jetson optimization notes.

Read the offline architecture corpus for the matching toolkit, PTX and binary utilities, then the tuning guide for the device generation. Check the deployed toolkit and SM first. An architecture guide describes capabilities; the board power envelope and measured workload decide which optimization wins.

## Expected output

Report baseline and candidate correctness, component timings, end-to-end results, workload range, clocks and thermals.

## Limitations

A host trace or another GPU generation cannot establish the target board’s result.

## References

Read [sources and offline references](references/sources.md) for the applicable architecture, standard or API.
