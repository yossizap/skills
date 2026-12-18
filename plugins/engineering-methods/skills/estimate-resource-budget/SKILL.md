---
name: estimate-resource-budget
description: Estimate compute, memory, storage, bandwidth, timing, or lab capacity from workload dimensions and measured constraints. Use before sizing a design or claiming a target will fit.
---

> **Liàng rù wéi chū** — 量入为出

Budget peak concurrent demand and reserve against capacity in the same units.

# Estimate a resource budget

State the decision, target, workload range, and limiting resource. Derive units from independently checked dimensions before choosing an implementation. Separate fixed cost, cost per item, peak concurrent state, and sustained rate. Account for buffers, copies, alignment, metadata, allocator overhead, and contention when they can affect the limit.

For periodic work, multiply independent items per interval by time per item. Compare with interval length times genuinely independent workers. Round indivisible jobs per worker down when they must finish within the window. Budget cold backlog separately. While arrivals continue, only spare throughput drains it. Check the last customer served under the proposed batching order. Replay a slow job or retry at different positions in the schedule. A simulation with a single percentile duration tests one scenario and cannot establish a guarantee.

For a consequential sizing decision, run the arithmetic when tools are available. Cross-check by solving for the maximum sustainable workload. Put recurring calculations next to the maintained workload inputs so a change in assumptions can be replayed.

Use measured costs from the actual build and runtime where available. Identify each assumption and vary the uncertain inputs to show the crossover or capacity margin. A nominal datasheet limit, kernel time, or average load does not establish delivered throughput or tail latency. Tie estimates to the deployed architecture, clock or power mode, build options, and the actual default dispatch path.

Compare the estimate with an observed baseline and a feasibility threshold. If the estimate misses a target, identify the dominant term and a bounded experiment that could change it. For a proposed GPU path, budget host preparation, transfer or unified memory movement, launch, device work, synchronization, and peak memory alongside CPU fallback. Keep estimates separate from measured qualification.

**Worked example**

A framed stream produces 48,000 samples/s with 2 channels and 2 bytes per sample. Payload rate is 192,000 bytes/s. At 20 ms per frame, payload is 3,840 bytes per frame. Another 32 bytes of metadata per frame adds 1,600 bytes/s before transport headers.

Suppose the consumer can pause for 75 ms while the producer continues. The producer makes `ceil(75 / 20) = 4` frames during that interval, or 15,488 bytes with metadata. A four-frame queue is the minimum under that pause assumption. Add capacity for any frame already queued, burst variation, and the chosen occupancy margin, then measure the actual pause distribution. If production remains faster than consumption indefinitely, no finite queue can prevent eventual overflow. Reduce the sustained rate, increase consumer capacity, or define an explicit drop/backpressure policy.
