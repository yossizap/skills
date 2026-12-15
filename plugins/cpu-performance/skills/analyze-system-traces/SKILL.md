---
name: analyze-system-traces
description: Analyze an existing system or application timeline trace to locate latency, CPU scheduling, I/O, or repeated-work causes.
---

> **Shí shì qiú shì** — 实事求是

Tie each explanation to an interval in the trace.

# Analyze system traces

Establish the user's question, trace file and format, capture window, target process, and event or transaction that was slow. Reuse an existing trace first. For a new recording, capture the shortest representative interval with the relevant process, scheduler, I/O, and application markers, while considering recording overhead and privacy of trace contents. A trace is a timeline; a CPU sample profile is better for finding hot instructions without a timing question.

1. Verify the file opens and inventory its clock range, processes, tracks, scheduler events, counters, and app slices. Check for lost events, missing symbols, or a capture that missed the symptom. Do not infer absence of work from an absent track.
2. Anchor the problematic transaction to timestamps. Compare it with a healthy instance or target budget. Break elapsed time into running, runnable, sleeping, blocked, and downstream activity where the trace permits. Look for repeated work and resource contention on the critical path.
3. For Perfetto-compatible traces, use the UI to inspect the interval and `trace_processor` or PerfettoSQL for counts and durations. Discover the actual schema before writing a query. The `slice` table covers timed markers; `sched` covers CPU execution; `thread_state` includes running, runnable and blocked intervals. Join by trace IDs and convert nanoseconds explicitly. For several related queries, reuse one loaded trace session when supported by the installed processor.
4. Correlate a delay with its producer: a wakeup, I/O completion, lock release, device operation, or upstream task. Temporal overlap alone does not prove causation. If the trace lacks the needed signal, propose a narrowly targeted recapture rather than filling the gap with a guess.
5. Summarize the measured interval, worst contributors, query or UI path, and remaining uncertainty. Save a short reproducible report with validated queries for a multi-step investigation; a one-query answer can stay in the response.

Example PerfettoSQL starting point, after checking that `slice` exists:

```sql
SELECT name, COUNT(*) AS occurrences, SUM(dur) / 1e6 AS total_ms
FROM slice WHERE dur > 0
GROUP BY name ORDER BY total_ms DESC LIMIT 10;
```

This ranks total slice duration, not critical-path time; nested slices may double count. Inspect the selected interval before attributing a slowdown.
