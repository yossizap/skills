---
name: modelsim-headless
description: Automate ModelSim or Questa simulation with explicit libraries, data files, failure exits and checked completion.
---

> **Shèn zhōng rú shǐ, zé wú bài shì** — 慎终如始，则无败事

Prove the test reached its completion condition and that a failing assertion reaches the shell.

# Headless ModelSim and Questa

Resolve selected simulator/version, HDL dialects, source order, generics, vendor libraries and data-file lookup. Use an isolated work library and preserve the source/data directory layout unless the project intentionally stages a flat fixture. For a demonstrated legacy path/encoding problem, retry in a short ASCII path; do not assume all installations reject spaces or non-ASCII paths.

Generate Tcl/.do paths from the selected environment. Use `vlib`/`vmap`, compile with the appropriate `vlog`/`vcom` options, then `vsim -c` with the selected top/libraries. Handle errors and breaks with nonzero exits, and have the testbench's assertions and scoreboard determine success. A completion sentinel alone does not prove comparisons ran. Use a simulation watchdog and an outer process timeout.

Keep numeric/metavalue warnings visible during diagnosis. Suppress only understood, scoped startup messages after reset/initialization behavior has been checked. Read latency for memories such as altsyncram depends on the selected port/register configuration; derive it from the actual model/settings rather than assuming a universal two-cycle delay.

When parsing Quartus MIFs, support declared address/data radices, CONTENT BEGIN/END, repeated address ranges, widths and depths. Reject out-of-range or malformed entries. Preserve declared bit/word ordering; a packed row's pixel ordering comes from the actual design contract.

Report compiled inputs, library/model versions, compared counts, simulation result and exclusions. Vendor-library simulation does not establish board timing or physical behavior.
