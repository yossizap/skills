---
name: semgrep
description: Run or refine a targeted local Semgrep rule for a known code pattern, or perform an explicitly requested scan with selected staged rules.
---

> **Gōng yù shàn qí shì, bì xiān lì qí qì** — 工欲善其事，必先利其器

Inspect maintained tools and working implementations before replacing them.

# Targeted Semgrep checks

Use for AST-aware pattern searches or an explicitly requested Semgrep scan. Start with the known bug, rule and relevant paths when available. Resolve the installed engine/version and supported languages; do not assume cross-file or interprocedural features are present in every edition.

Use a pinned local rule file/directory offline, with explicit scope and output paths. For a typical supported CLI:

```sh
semgrep scan --metrics=off --config /path/to/local-rules.yaml \
  --sarif --output /path/to/run/results.sarif /path/to/selected-source
```

Check local help and the owner's settings for update/network behavior; metrics-off alone is not a network sandbox. Avoid `--config auto` and registry aliases for offline checks. Keep a record of excluded, unsupported, skipped or failed files and partial results. Interpret process exit codes with the selected options: matching findings and engine failures are different outcomes.

Before generalizing a custom rule, ensure it catches a known positive and rejects a relevant allowed lookalike. Use precise AST constraints or taint source/sanitizer/sink semantics where the available engine supports them. Regex/name similarity is a candidate, not a proof of an application bug.

Read [rule calibration and result handling](references/rule-calibration.md) for pattern expansion and triage. Run only the relevant rules unless a broader scan was requested. Report actual confirmed findings and material scan gaps; no mandatory approval round, agent fan-out or comprehensive report is added by this skill.

For a new detector, read [custom rule authoring](references/rule-authoring.md); keep a calibrated positive/negative fixture with the rule.
