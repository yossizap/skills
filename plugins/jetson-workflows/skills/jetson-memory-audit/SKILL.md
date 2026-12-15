---
name: jetson-memory-audit
description: Measure Jetson memory pressure and compare matched before/after observations without confusing page cache, GPU allocations and free memory.
---

> **Zì xì shì dà zhě bù jìn, zì dà shì xì zhě bù míng** — 自细视大者不尽，自大视细者不明

Compare matched workloads and account for shared allocations before adding memory totals.

# Jetson memory accounting

Use `scripts/audit.sh` for a read-only memory-focused snapshot. It uses the sibling jetson-diagnostic helpers packaged in the same bundle. Match target, workload, runtime and observation interval for a before/after comparison.

Separate anonymous/process memory, shared buffers, reclaimable file cache, swap and the available NvMap/GPU accounting surface. A process exit can leave another owner or allocator cache; a change in free memory alone does not identify the cause. Desktop nvidia-smi assumptions need not hold on integrated Jetson memory.

Read [memory interpretation](references/memory-interpretation.md) before diagnosing retained allocations. Older L4T driver/runtime limitations require exact version evidence; do not apply a modern release workaround to another generation from its name alone.

The import omits automatic cache-dropping and service changes. If a separate task changes an owner/cache policy, capture baseline, resulting workload behavior and memory state through its maintained procedure. Report measured values and unknown sources rather than claiming memory was reclaimed from a command's success.
