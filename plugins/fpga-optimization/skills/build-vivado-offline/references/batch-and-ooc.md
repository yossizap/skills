# Vivado batch and out-of-context reports

Use the owning project's maintained Tcl flow. Resolve actual part, top, ordered sources/includes/defines, IP and XDC before synthesis. For an isolated OOC estimate, supply the selected clock constraints, run `synth_design -mode out_of_context`, then `report_utilization` and `report_timing_summary`. Retain Tcl, logs and reports with input identity.

Run `vivado -mode batch -source run.tcl` with a unique work directory and an explicit failure exit in the script's error path. A shell process exit or a parsed log line is not enough if Tcl swallowed an error. Validate that expected timing paths and report fields exist; a missing path must not become a zero-slack pass.

Separate Vivado invocations per independent experiment when that simplifies project state. Multiple synthesis/design operations can be valid with correct Tcl lifecycle management; do not treat one local failure as an API restriction. Pick clock targets from the actual design contract. Report negative slack as a failure at that target, with OOC versus routed scope; avoid universal CRC frequency limits or invented Fmax claims.

Preserve diagnostic logs according to the project's retention policy. On Windows, use a matching shell/tool environment and quote paths; a temporary command file can simplify multi-step environment setup. Do not assume a shell or installed compiler works until its selected executable is checked.

Return to the parent skill for complete build/source/IP identity. Keep OOC estimates, routed timing and physical qualification distinct.
