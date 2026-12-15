---
name: yosys
description: Synthesize and inspect RTL with Yosys, select supported frontends and target mappings, and check netlist equivalence.
license: ISC
metadata:
  upstream-version: "0.50"
---

> **Wù yǒu běn mò, shì yǒu zhōng shǐ** — 物有本末，事有终始

Check the elaborated top and target mapping before drawing conclusions from cell counts.

# Yosys synthesis and inspection

Identify the executable/version, top, parameters, source list, includes/defines, target family and downstream netlist contract. EDAPack's packaged frontend capabilities need not match another Yosys installation. Check `yosys -V`, `yosys -h`, and `yosys -p 'help read_slang'` before using slang. Load a plugin only when the selected installation requires and provides it. `read_slang -f` denotes a file list in slang-style options; use `read_slang top.sv` for a source file after checking help.

A basic inspection flow is:

```sh
yosys -l build.log -p 'read_verilog top.v; hierarchy -check -top top; proc; opt; check; stat'
```

Use the maintained target-specific flow (`synth_ice40`, `synth_ecp5`, `synth_xilinx`, etc.) and its actual part/family options. Yosys synthesis and technology mapping are separate from place/route, timing closure and device programming. Check `help synth_xilinx` for supported families; do not assume all Xilinx flows depend on prjxray.

The built-in frontend supports a subset of SystemVerilog. Choose a supported slang frontend or sv2v conversion when needed, preserving packages, includes, defines and parameter choices. Retain the selected translation and generated netlist identity. Inspect black boxes, driver/width warnings, memories, inferred arithmetic and resource changes.

For equivalence, preserve distinct gold/gate designs, match ports and reset/initial-state assumptions, build an equivalence module or miter, and run the appropriate proof. With `equiv_*`, select the equivalence top before processing and finish with `equiv_status -assert`; an unresolved cell or printed summary must fail an automated success claim. Use sequential methods where combinational matching is insufficient.

See [CLI notes](references/cli-cheatsheet.md), [failure diagnosis](references/error-recipes.md) and [source references](references/docs-index.md). Included examples are small synthesis fixtures; they do not qualify a target device.
