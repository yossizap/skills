# Jetson memory observations

Use the diagnostic snapshot's declared memory source and kernel/runtime identity. Integrated CPU/GPU memory, NvMap/shared buffers and process RSS do not necessarily sum into disjoint allocations. Shared pages, file cache and allocator pools can be counted differently.

Measure the same workload interval before/after an explicitly requested change. Preserve process ownership, concurrent services, swap and memory pressure. A fall in free memory can be reclaimable cache; a process exiting does not prove that all shared allocations or driver state were released. Do not automatically drop caches to make a comparison look better.

Version-specific allocation/driver workarounds require the matching L4T release and a reproduced condition. The imported audit helper only collects data through its packaged diagnostic sibling. Missing observations remain unavailable; it does not certify memory reclamation.
