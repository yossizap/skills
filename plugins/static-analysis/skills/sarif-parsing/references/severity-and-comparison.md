# SARIF severity and comparison

Common driver-rule resolution is result.level, then the matched rule.defaultConfiguration.level, then SARIF's default warning. Non-fail result kinds are not failing diagnostics. The helper intentionally covers that common subset; invocation ruleConfigurationOverrides, extension rules and URI base-ID mappings require additional interpretation when present.

Preserve the run and raw result. A security-severity score is not the same field as error/warning/note. Suppressed and baseline results need explicit treatment in a gate. A valid JSON document or version string is not full SARIF schema validation or evidence of a completed scan.

Fingerprints need normalized full source identity. Keep tool identity separate when combining runs because a rule ID is not globally unique. Distinct directories can contain equal basenames and line numbers. Moved code, source revisions and changed rulepacks complicate new/fixed claims. For a failed or narrower current scan, label absent findings unresolved rather than fixed.

The bundled helper's summary command is `python3 resources/sarif_helpers.py results.sarif`; use the installed interpreter that supports its code. Its functions can extract/filter/summarize common findings and compare like-for-like sets. An output summary does not run the scanner or reproduce its missing paths.
