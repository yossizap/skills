# Measurement and comparison

Use a unique run directory. Preserve command, source state (including relevant
dirty/nested state), binary and input hashes, compiler executable/version,
linker, effective flags, build type, LTO/PGO identity, and feature choices.
Record target/OS/runtime, CPU affinity, SMT, power policy, effective clocks,
cooling, thermal state, background load, and instrumentation when relevant.
Keep private material and bulk generated data under the project's evidence policy.

Match all non-experimental conditions. Treat changed corpora, scorer/model,
precision, workload mix, concurrency, runtime, telemetry, or harness behavior as
an explicit new stratum or experiment. If correcting a benchmark artifact,
establish a new baseline rather than silently rewriting a previous run.

Use repeated independent runs and paired or randomized/alternating A/B ordering
appropriate to drift. Choose sample size and a noise budget for the decision;
do not impose one universal repetition count or percentage threshold. Preserve
every sample. Label environment/instrumentation failures; avoid deleting an
outlier, selectively retrying a losing case, or relaxing gates after the result.

Keep warmup, debug, sanitizer, profiler, and release-like samples separate unless
equivalence is established. Place a profiler around the actual scoped workload,
not only its launcher. Account for asynchronous completion and drain work in the
timed boundary. A device event duration, kernel duration, and complete request
latency answer different questions.

Retain raw observations before aggregates with bounded recording that does not
distort timed work. Reconcile submitted, completed, rejected, cancelled, invalid,
late, timed-out, and dropped work where applicable. Report sample counts,
throughput of valid useful work, queue delay, tails, memory, and uncertainty.
Contiguous event blocks are needed to reconstruct correlated stalls; separate
percentiles cannot recover that information.

Verify artifact paths, sizes, hashes, and manifest consistency with the existing
evidence tooling. Finalization establishes integrity, not semantic correctness.
Label conclusions precisely: leaf, cached workload, complete offline product,
target-correct, target-sustained, modeled cycles, or live hardware, using the
repository's vocabulary. A requested load is not demonstrated service capacity.

## Acquisition control and bounded execution

Qualify application correctness before a performance claim. Declare every comparison axis and keep undeclared axes matched. ABBA can expose short-term drift during development; a seeded randomized complete block schedule is useful for a claim. Five independent blocks are an example floor when uncertainty matters, not a universal requirement. Choose repetition count from the observed noise and decision cost. Keep instrumented runs separate from release-like runs.

Preflight dependencies, target headroom, and conflicting workload processes. Give each launch a unique run directory and owned PID or process group. On completion, timeout, cancellation, or signal, send the declared graceful signal, wait a bounded interval, escalate if needed, stop telemetry children, and verify that owned processes ended. Do not kill by a broad process-name pattern on a shared target.

Apply a declared stabilization and cooldown policy. Stop or mark a block inconclusive when temperature or throttling drifts beyond policy. Do not selectively rerun a hot or losing point. A capacity search may enumerate points and refine a pass/fail bracket, but the application owns arrival, correctness, queue, tail, and promotion gates. Retain completed, failed, timed-out, cancelled, unavailable, and infrastructure-failed outcomes. Too few trials, an unbracketed passing point, or an effect below the noise floor supports an inconclusive result.
