---
name: sarif-parsing
description: Read, compare and deduplicate existing SARIF results with inherited rule severity, stable finding identity and preserved scan completeness.
---

> **Gōng yù shàn qí shì, bì xiān lì qí qì** — 工欲善其事，必先利其器

Inspect maintained tools and working implementations before replacing them.

# SARIF result processing

Use for existing scanner results, not to launch new scans. Preserve each run's tool/version, source/configuration, rulepack, invocation outcome and baseline identity. A zero-result partial/failed run is not a clean analysis.

For SARIF 2.1.0, effective level can live on the result or its matched rule's default configuration; absence of result.level is not absence of a finding. Match ruleIndex only when valid, otherwise use ruleId. Keep non-failing informational/pass records separate from failing diagnostics. Tool security-score metadata and error/warning/note levels describe different dimensions.

Use the bundled standard-library [helpers](resources/sarif_helpers.py) for common driver-rule results, inherited levels, path-aware fingerprints, summaries and same-scope diffs. Their resolver omits invocation rule-configuration overrides and extension-component rule lookup; inspect those structures separately when present. A version check is not full schema validation. Helpers do not automatically reproduce URI base-ID, source-root or load-address resolution.

Partition cross-tool runs or preserve tool identity before deduplication. Match fingerprints and the full normalized source path, rule, range and message as appropriate; same basename/line in different directories is not the same finding. A code move or changed query/model can change fingerprints without a new defect. Suppressions, baselineState and result kinds need explicit interpretation.

Read [severity and comparison notes](references/severity-and-comparison.md) when building a CI gate or comparing baselines. Keep raw findings and run provenance available; filtering is not deletion of the underlying evidence. Report new, unchanged, absent and unresolved findings in the context of scan completeness. Absence from a partial current scan does not establish a fixed bug.
