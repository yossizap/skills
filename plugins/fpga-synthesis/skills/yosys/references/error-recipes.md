# Yosys diagnosis

Module not found: inspect the ordered source list, top, parameters and libraries. Syntax error: distinguish malformed RTL from an unsupported frontend construct; check installed slang or use sv2v when appropriate. Undriven wires and inferred latches are different findings; inspect their actual driver and combinational coverage. Logic loop: inspect `scc` output and the dependency graph. Unsupported primitive: verify target family and mapping libraries. Preserve the full log; `-T` hides the footer and is not a backtrace option.
