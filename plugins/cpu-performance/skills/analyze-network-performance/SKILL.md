---
name: analyze-network-performance
description: Analyze throughput, latency, jitter, and loss for a known application data stream between authorized endpoints, with a reproducible workload and bottleneck evidence.
---

> **Liàng tǐ cái yī** — 量体裁衣

Match packet size, direction and concurrency to the real stream. Check what reached the receiver.

# Analyze network performance

Use this for a named application path with known endpoints and an observed performance question. Establish the stream's transport, direction, message or frame size, rate, concurrency, burst pattern, latency budget, and loss tolerance. Work only within the supplied or administered path and approved test window; a broad host or service discovery campaign is outside this workflow. If those inputs are missing, derive them from the application configuration or a provided trace before generating load.

## Choose the measurement

Measure application goodput at the receiver over a stated interval, along with end-to-end latency or age, jitter or interarrival spread, loss/reordering, and queue/backpressure behavior as relevant. Keep offered load, delivered load, and link or transport throughput distinct. Check clocks or use round-trip timing when one-way clocks are not synchronized. Record packet/record size, pacing, protocol, payload format, test duration, and both endpoint CPU, memory, interface counters, and socket errors. A link-rate result alone does not establish the application's deadline or goodput.

Use a representative replay or bounded synthetic stream first. Include idle, normal, and peak bursts only when they occur in the workload. Run a baseline with the same application settings, then change one factor at a time: payload size, pacing, concurrency, direction, or transport setting. Repeat runs after warm-up and preserve raw time series to expose stalls and tails. Avoid saturating a shared network without an agreed load budget. When permitted, `iperf3` can isolate TCP/UDP path capacity and direction; match its stream count and duration to the question and save JSON. It cannot substitute for the application's own measurement.

## Locate and explain the limit

Compare sender timestamps and byte counts with receiver observations. Correlate throughput drops or tail latency with retransmits, drops, queue occupancy, CPU saturation, interrupt load, or application backpressure. For TCP, account for RTT and receive-window/BDP constraints before attributing a shortfall to physical bandwidth. For UDP, report actual receive loss and jitter at the offered rate. Treat a change as evidence of a bottleneck only when the relevant counters or controlled comparison support it.

Report the workload and endpoint revisions, route or topology already known, time window, tool versions, repetitions, measured distribution and units, target threshold, and raw artifact locations. Separate observed metrics, likely cause, and untested alternatives. State whether the application meets its stated budget under the tested conditions; avoid extrapolating to other paths or loads.
