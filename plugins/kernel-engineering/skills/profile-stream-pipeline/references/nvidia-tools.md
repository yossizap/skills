# Nsight and Tracy procedures for general workloads

NVIDIA's omniperf profiling skills provide examples of Tracy protocol matching, capture finalization, CSV export and Nsight SQLite analysis. Their renderer zones and Kit/Isaac settings are application-specific. Preserve only stages the workload actually defines.

For a supported NVIDIA stack, inspect nsys profile --help and select CUDA/NVTX plus the relevant host events. Capture a known workload with a unique output name, retaining the report, source/build identity and effective profiler options. Use nsys export --type=sqlite on that report when automated queries are useful. Inspect the actual table schema before issuing SQL; exported event schemas vary by tool version.

Keep host launch, device work, synchronization and queue waits on a common timeline. Concurrent kernel durations may overlap; their sum is not caller elapsed time. Use NVTX phase boundaries supplied by the application. A slow frame or batch can be startup work, a mode transition or a steady-state stall; classify it from events rather than discarding it solely for exceeding a median.

For Tracy, use a capture binary with a protocol matching the instrumented client. Retain a finalized .tracy file and use its matching csvexport or GUI to inspect ranges and inclusive/exclusive zones. Record the frame or batch interval used for comparisons. Profiled build behavior explains a hypothesis; compare the final release workload independently.

On a legacy Jetson, use the BSP-supported toolchain and its versioned manual. Newer nsys or Compute Sanitizer flags may be unavailable on a CUDA 10.2 device.

Primary upstream procedures reviewed
- https://github.com/NVIDIA/omniperf/blob/a68f3894b/.agents/skills/profiling/SKILL.md
- https://github.com/NVIDIA/omniperf/blob/a68f3894b/.agents/skills/nsys-analyze/SKILL.md
