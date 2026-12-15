---
name: optimize-build-time
description: Diagnose and reduce slow software builds or rebuilds while preserving output correctness and dependency behavior. Use for long configure, compile, link, generation, or CI build stages.
---

> **Zhī suǒ xiān hòu, zé jìn dào yǐ** — 知所先后，则近道矣

Find the critical path. A shorter task only saves wall time if something was waiting for it.

# Optimize build time

Define the developer or CI wait that matters: clean build, no-op build, one-file rebuild, or a particular target. Capture source revision, generator, toolchain, flags, cache state, host resources, parallelism, and wall time for each stage. Reproduce the build with the maintained command and verify its outputs first. A warm incremental build and a clean build answer different questions.

Collect stage evidence from the existing build tool: configure trace where supported, verbose commands or build logs, per-step timings, dependency graph, critical path, CPU and memory use, and cache hit rate. For CMake, `--profiling-format=google-trace --profiling-output=<path>` profiles CMake script execution during configure; it does not profile compilation. For Ninja, run `ninja -C build -n -d explain target` after a no-op build and a representative edit. Follow unexpected dirty edges with `ninja -C build -t query target`. Use actual timings from the build log to prioritize changes. Summed parallel step durations can exceed wall time. Identify whether elapsed time comes from serial dependencies, expensive commands, excess rebuilds, or resource contention before changing flags or parallelism.

Choose one bounded change tied to the measured cause. Examples: narrow a generated header dependency that rebuilds unrelated targets; separate an expensive code-generation step from targets that do not consume it; increase jobs only while memory and I/O remain healthy; configure a compiler cache only where its hit behavior is measured. Do not hide work by omitting required targets or reusing stale outputs.

Compare baseline and candidate with matched source, machine, toolchain, caches, and job counts. Run repeated clean and relevant incremental scenarios, including an edit that should rebuild affected consumers and one that should not. Check artifact correctness and test results. Report stage timings, total wall time, variance, critical-path explanation, resource costs, and any portability or cache assumptions. Use `run-reproducible-benchmark` for rigorous performance comparison; use `diagnose-cmake-linking` when the issue is a link failure rather than elapsed time.
