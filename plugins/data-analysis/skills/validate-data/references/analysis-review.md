# Analysis review checks

Trace the unit of observation through ingestion, filtering, joins, aggregation and plotting. Check one concrete item and the total/denominator independently. One-to-many joins, duplicate captures, unit changes, integer truncation and mixing epochs/time zones can produce convincing wrong summaries.

Compare like workloads and versions. Identify excluded errors/timeouts, incomplete runs and whether samples are independent. Preserve measurement resolution, calibration and missing/invalid populations. A source reporting zero and a source being absent must not become the same value.

For a chart/table, inspect axes, baseline, binning/smoothing, labels/units and uncertainty. A plot of per-sample values may conceal per-run failure. When a conclusion is too broad, narrow it to the actual tested hardware/configuration rather than substituting an unrelated benchmark.

Review requested numerical claims rather than forcing a comprehensive audit checklist on every small calculation. Keep the raw inputs/code identity and the specific correction or limitation retrievable.
