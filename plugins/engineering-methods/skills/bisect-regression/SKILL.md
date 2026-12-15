---
name: bisect-regression
description: Locate the change that introduced a reproducible functional or performance regression across source revisions. Use when a known-good and known-bad revision can be tested with the same observable behavior.
---

> **Xún xù jiàn jìn** — 循序渐进

Run the same classifier at both endpoints. Keep an unbuildable revision distinct from a failing one.

# Bisect a regression

Define the property that changed, its direction, the good and bad revisions, and a command or observation that classifies a revision. Confirm both endpoints under comparable inputs, toolchain, runtime, and environment. If either endpoint fails its assigned classification, repair the test or range before searching. For performance, use `run-reproducible-benchmark` to design the measurement and a threshold with a guard band; a single noisy timing is not a sound classifier.

Protect the worktree: record branch, HEAD, dirty state, and untracked files. Use a separate worktree when checkout would disturb local work. Check whether submodules, generated files, dependencies, or per-revision build steps need refresh. Keep the harness outside the changing checkout or otherwise ensure it remains stable across revisions.

Use `git bisect start <bad> <good>` and classify each revision with `git bisect good`, `git bisect bad`, or `git bisect skip` when it cannot be tested. Automate with `git bisect run <script>` only after the script classifies both endpoints correctly. In that script, exit 0 for good, 1 for bad, and 125 for an untestable revision. A build failure is a regression only if buildability is the property under test; otherwise skip it. Keep logs and metric samples keyed by commit.

For example, if request latency rose from about 90 ms to 130 ms, first confirm that both endpoints use the same workload and that repeated samples separate around a predeclared boundary. At each midpoint, build that checkout, run correctness and latency checks, then classify only when the evidence clears the boundary. Repeat uncertain samples or skip that revision; do not force a classification from noise.

At the reported boundary, retest the candidate and its parent with the same harness. Inspect the diff and trace the mechanism; the first bad commit is a locator, not proof that every changed line caused the regression. Run `git bisect log` for an auditable search record and `git bisect reset` to restore checkout state. Report the range, endpoint evidence, skipped commits, boundary retest, suspected cause, and any ambiguity.
