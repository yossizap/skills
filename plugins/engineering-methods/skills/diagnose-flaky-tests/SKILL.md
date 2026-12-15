---
name: diagnose-flaky-tests
description: Reproduce and diagnose tests that intermittently pass and fail under apparently identical source revisions. Use for suspected timing, ordering, concurrency, environment, or shared-state failures in test suites and CI.
---

> **Yú ér yǔ, hé yě? Yuē: wú hé yě, yóu bù yú ér yǔ yě** — 雩而雨，何也？曰：无何也，犹不雩而雨也

One pass after a change proves little. Compare failure rates with and without the suspected condition.

# Diagnose flaky tests

Capture the exact failing test, revision, runner command, seed, CI job, logs, platform, dependency versions, and whether the failure is an assertion, timeout, crash, or setup error. State the observed failure rate only with its run count. Preserve an original failing artifact before changing the test.

Rerun the smallest failing scope repeatedly under the original conditions. Then vary one suspected condition at a time: test alone versus suite, fixed versus shuffled order, serial versus parallel, warm versus clean state, local versus CI environment. Record seeds, order, worker count, timing, and outcomes. If the failure requires another test, reduce the preceding sequence until the state leak is clear. If it requires concurrency, inspect synchronization and resource ownership rather than treating a longer timeout as proof of repair.

Look for shared mutable state, leaked files or ports, clock and timezone dependence, nondeterministic iteration, unawaited work, external services, resource exhaustion, and assumptions about scheduler order. Instrument the boundary that distinguishes passing from failing runs. Prefer a deterministic reproducer: for example, run a producer and consumer with a barrier that forces the previously rare ordering. Keep the test's intended assertion intact.

Fix the owning behavior or test isolation, then run the reproducer and the affected suite under both ordinary and stress conditions. Compare failure counts before and after; zero failures in a small sample gives limited confidence. Quarantine or rerun policy may protect CI temporarily, but document the unresolved cause and owner. Report observed trigger, root cause evidence, fix, run counts, and remaining uncertainty. For a regression with stable good and bad revisions, use `bisect-regression` after obtaining a reliable classifier.
