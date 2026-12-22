---
name: validate-data
description: Review a numerical analysis or presentation for data lineage, aggregation errors, uncertainty and conclusions unsupported by the measured scope.
---

> **Wù yǒu běn mò, shì yǒu zhōng shǐ** — 物有本末，事有终始

Trace a reported value back through joins, exclusions and unit conversions to the original observation.

# Validate an analysis before sharing

For claims such as “fastest”, identify the candidates actually compared, metric, hardware and workload. State “lowest median latency among the tested configurations” only if the results support it. Distinguish an observed zero-failure run from a guarantee, and a named quality preset from a benchmark conclusion.

This skill reviews an existing analysis and its evidence; it does not start a new acquisition campaign by default. Use statistical-analysis for substantive inference and create-viz for chart authoring only when that work is part of the requested correction.


Identify the question, source snapshot, analysis code/query and claimed conclusion. Trace at least one meaningful result back to inputs, filters, joins, units and aggregation. Check denominator, duplicate rows, missing/censored values, rounding, time windows and grouping. Keep acquisition time distinct from processing/display time.

For experiments, check independent replication, matched baselines, warm-up, clock/rate configuration, outliers and correlated observations. An aggregate chart may conceal failures or mode changes. Spot-check totals and edge cases against an independent calculation rather than relying only on the generating function.

Review plot axes, logarithmic scales, uncertainty, sample/run counts and excluded populations. Distinguish measured, simulated, estimated and documentation-derived values. A supported observation may not support a causal or cross-platform claim.

Use [analysis review checks](references/analysis-review.md) where a query, graph or benchmark conclusion is ambiguous. Fix or report material errors and qualify conclusions; do not require a long audit report for a simple calculation. Existing statistical-analysis and artifact-review workflows supply deeper methods when the task needs them.

## Audit a comparison table

Rejoin the planned matrix to raw records by model, condition, case and repeat. Reject duplicates and mismatched answer keys. Recompute gains and losses from the same complete pairs; check that their difference matches the change in passes. Keep missing and blocked observations separate from invalid answers. Verify denominators at every aggregation level and inspect at least one regression against the source. Report unknown usage as unavailable. A replay establishes scoring consistency; only fresh observations measure current behavior.
