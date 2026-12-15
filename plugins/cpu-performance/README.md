# CPU Performance

CPU profiling, C++ parallelism and numerical backend analysis.

## When to use

CPU execution, memory behavior, oneTBB or NumPy/SciPy backend selection needs evidence.

## Skills

| Skill | Use for |
|---|---|
| [analyze-network-performance](skills/analyze-network-performance/SKILL.md) | Analyze throughput, latency, jitter, and loss for a known application data stream between authorized endpoints, with a reproducible workload and bottleneck evidence. |
| [diagnose-memory-growth](skills/diagnose-memory-growth/SKILL.md) | Diagnose sustained process memory growth, native heap retention, or allocation churn from repeated measurements and allocation evidence. |
| [diagnose-native-concurrency](skills/diagnose-native-concurrency/SKILL.md) | Diagnose a native application's data races, deadlocks, thread stalls, lock contention, scheduling delay, or poor scaling using timing and thread-state evidence. |
| [analyze-system-traces](skills/analyze-system-traces/SKILL.md) | Analyze an existing system or application timeline trace to locate latency, CPU scheduling, I/O, or repeated-work causes. |
| [linux-perf](skills/linux-perf/SKILL.md) | Linux CPU profiling and hardware-counter interpretation. |
| [performance-patterns](skills/performance-patterns/SKILL.md) | Interpret CPU execution patterns and test measured optimization hypotheses. |
| [onetbb-quickstart](skills/onetbb-quickstart/SKILL.md) | Use oneTBB parallel loops/reductions and CMake integration for a requested C++ parallelization task. |
| [mkl-extension-advisor](skills/mkl-extension-advisor/SKILL.md) | Use installed NumPy/SciPy runtime evidence to assess MKL FFT, random and math extension applicability. |

## Usage

Example task: “Profile this workload and assess whether a parallel reduction improves it.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Use representative inputs and available target/runtime tools. Vendor/backend availability does not establish a speedup.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
