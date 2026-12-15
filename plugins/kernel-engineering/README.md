# Kernel Engineering

CPU, DSP and embedded CUDA code generation, optimization and pipeline profiling.

## When to use

A measured hot loop, generated assembly or stream pipeline needs investigation.

## Skills

| Skill | Use for |
|---|---|
| [inspect-kernel-codegen](skills/inspect-kernel-codegen/SKILL.md) | Check compiled CPU, DSP or CUDA hot loops against a code generation hypothesis after establishing scalar parity. |
| [optimize-embedded-cuda](skills/optimize-embedded-cuda/SKILL.md) | Optimize an existing CUDA workload on a Jetson or comparable embedded GPU under latency, throughput, power or memory constraints. |
| [profile-stream-pipeline](skills/profile-stream-pipeline/SKILL.md) | Diagnose throughput or latency loss across producer, queue, CPU worker, CUDA stage or output sink using Tracy, Linux perf, Callgrind/Cachegrind or KCachegrind reports. |

## Usage

Example task: “Inspect the compiled DSP hot loop and explain the measured bottleneck.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Use the selected target toolchain, representative input and available profiler. Keep CPU, GPU, emulator and actual device evidence distinct.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
