# Custom rule authoring

Choose the exact bad operation, language and desired matches before picking a pattern. Use pattern/patterns for syntax, pattern-either for alternatives and a supported taint mode only when dataflow is the actual question. Metavariable equality, typed constraints and pattern-inside/not can separate structurally similar allowed code; check parser/edition support.

Build a minimal known-positive and a useful allowed-negative fixture. Use the installed CLI's supported `--test` workflow with language-appropriate `ruleid`/`ok` annotations immediately before the expected result line. Validate rule syntax as well as fixture results. Add variants only when they reflect the root cause; a giant rule matching every suspicious API is not a calibrated detector.

Keep rule ID, language, message and supported severity schema explicit. CLI/severity vocabulary evolves, so follow the installed engine rather than treating a legacy/new spelling as universally required. Preserve rulepack and fixture identity for offline runs.

For taint models, test source, propagation, sanitizers and sinks independently, including a sanitizer that validates the wrong value or unit. Cross-file capabilities depend on the actual engine. Return the tested local rule and relevant limitations; a separate comprehensive audit is unnecessary.
