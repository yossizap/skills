---
name: diagnose-memory-growth
description: Diagnose sustained process memory growth, native heap retention, or allocation churn from repeated measurements and allocation evidence.
---

> **Bù jī xiǎo liú, wú yǐ chéng jiāng hǎi** — 不积小流，无以成江海

Compare live allocations at matching cleanup points. Separate retained objects from allocator reserves.

# Diagnose memory growth

Define the process, workload, warm-up, observation window, and memory limit or symptom. Record software build and runtime conditions. First decide whether the concern is peak usage, steady growth, churn with collection, or memory retained after work completes. A rising RSS alone does not establish a leak.

1. Reproduce a fixed sequence several times, with idle or cleanup points. Capture process RSS or private memory and, where available, allocator live bytes, heap size, object counts, and allocation rate at the same points. Compare matched phases rather than arbitrary timestamps.
2. Classify the divergence. Live allocated bytes rising after cleanup suggests retention. High total allocations with stable live bytes suggests churn. RSS rising while live bytes stay flat can reflect allocator caches, fragmentation, mapped files, or stacks. Separate Java/Kotlin, native, graphics, and mapped memory where the platform exposes them.
3. Select evidence by suspected owner. For native C/C++, use an allocation profile with allocation and free stacks, or compare heap snapshots before and after repeated work. On Android 10+, Perfetto heapprofd can sample native allocation and deallocation stacks; its requested allocation bytes are not equivalent to RSS. For managed objects, compare heap dumps and retained paths. On Android, a heap dump can itself temporarily increase Java memory.
4. Identify the growing allocation site or retained object path and tie it to the repeated action. Distinguish reachable intentional caches from objects that should have been released. Check lifetime and ownership in code before editing.
5. Apply a bounded fix, rerun the same sequence, and compare slope, post-cleanup level, peak, and behavior. Keep a representative baseline trace or snapshot with build identity.

On Linux hosts and Jetson, sample `/proc/$pid/smaps_rollup` at matching checkpoints if available. Compare RSS, proportional share (PSS) and private dirty pages. Use `/proc/$pid/smaps` to localize growth by mapping and a symbolized Heaptrack run to attribute native allocations. Compare allocation sites with the uninstrumented trend. Process mappings alone cannot account for every device allocation.

For example, after ten image loads, RSS grows 80 MiB while sampled live malloc bytes return near baseline. Investigate allocator retention, image mappings, and graphics memory before calling it a native leak. If live bytes also rise and the same allocation stack dominates each cycle, trace the objects' release path.

Report units, sampling window, workload, memory metric definitions, observed growth per cycle or time, leading allocation site, and the verification run. Say when sampling, missing symbols, or platform accounting prevent a definitive owner.
