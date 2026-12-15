---
name: linux-perf
description: Capture or analyze Linux perf counters, samples and contention/scaling evidence for a specified workload or existing recording.
---

> **Jiàn wēi zhī zhù** — 见微知著

Connect a counter change to the code path that could explain it.

# Linux perf

Choose the requested operation before running commands. Use the installed perf version and event support for the host.

- **Existing recording/report:** inspect its workload, binary/build identity, symbols and sampling scope. Analyze it directly; do not repeat capture setup or require a rebuild.
- **New capture:** establish the representative command and recording scope, check supported events/permissions, and collect only the counters or samples needed. Preserve the original workload and optimization flags.
- **PTS workload:** use the [Phoronix Test Suite runner/profile](https://github.com/phoronix-test-suite/phoronix-test-suite). Preserve its selected version, data and arguments. This is routing to an existing tool, not a dependency on an uninstalled skill.

Read the relevant section of [capture and analysis procedures](references/perf-workflows.md): hardware counters, hotspot sampling, contention, scaling, or a requested shareable report. Read [building blocks](references/building-blocks.md) only for the operation needed. Source-pattern optimization is a separate step justified by the measured path, not an automatic rewrite after collecting a profile.

Report the observed bottleneck, evidence scope and any missing symbol/event information. Reuse existing evidence when it answers the question; do not change host policy or install another benchmark framework just to open a recording.
