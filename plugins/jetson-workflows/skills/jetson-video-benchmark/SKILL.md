---
name: jetson-video-benchmark
description: Measure Jetson codec throughput, latency, resource use or output quality under a matched explicit workload and software surface.
---

> **Yù sù zé bù dá, jiàn xiǎo lì zé dà shì bù chéng** — 欲速则不达，见小利则大事不成

Count correctly delivered frames and drops alongside throughput under the same power and clock conditions.

# Benchmark a Jetson codec path

Use the same selected target/runtime/recipe and representative media for baseline/candidate. Pin software, clocks/power/thermal conditions, input storage/memory path, format, surfaces, rate control and concurrency. Warm-up, repetitions and duration should fit the workload and decision.

Count completed useful frames or bytes and distinguish decode, encode, end-to-end pipeline, host overhead and transfer cost. Synchronize asynchronous work at the intended boundary. Include drops/errors and verify valid output; nominal FPS without completed-frame accounting can hide backlog.

For quality comparisons, use aligned reference frames with declared crop/scale/color treatment and bitrate/rate-control settings. PSNR/SSIM and speed answer different questions; report both when requested. A modern SDK example does not establish the behavior of an older Jetson codec stack.

Read [benchmark interpretation](references/benchmark-interpretation.md). With no representative workload, provide a labeled planning estimate or reproducible method rather than fabricated measurements. Use the shared benchmark/statistical workflows for independence, tails and matched comparisons. Return actual command/media identity, counters, intervals, resource/thermal observations and limits.
