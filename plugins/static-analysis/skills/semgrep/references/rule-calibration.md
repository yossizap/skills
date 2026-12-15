# Calibrate a local rule

Begin with a known matching defect and an allowed lookalike. Use a local rule YAML with the actual language and smallest useful structural pattern. Verify both examples with the selected Semgrep engine, including its parser/edition capabilities, before broadening scope.

Separate a syntactic match from a feasible dataflow. For taint rules, verify source/sanitizer/sink semantics and any access-path/cross-function limitation. A guard checking bytes does not necessarily check element count; a bounds-looking function may validate another buffer. Negative tests should discriminate the actual missing condition.

Keep local config/rule identity, version and selected paths with the output. Report ignored/unsupported files, parser errors and timeouts. Metrics settings do not by themselves disable every update check or registry lookup; use staged config and the installed release's documented network settings. Record matches independently from scan errors and apply CI failure policy only when requested.
