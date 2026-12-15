---
name: sv2v
description: Translate supported synthesizable SystemVerilog into Verilog-2005 while preserving compilation inputs and checking downstream behavior.
license: BSD-3-Clause
metadata:
  upstream-version: "0.0.13"
---

> **Tīng qí yán ér guān qí xíng** — 听其言而观其行

Compare the translated design with the original under matching defines, parameters and stimuli.

# sv2v SystemVerilog conversion

Record the sv2v executable/version and the destination tool/dialect. Pass the complete compilation unit, including packages/interfaces, includes and defines, in the intended order:

```sh
sv2v -Iincludes -DSYNTHESIS pkg.sv top.sv > out.v
```

Use `--help` for the selected version. Portable choices include stdout redirection, `-w out.v`, `-I DIR`, `-D NAME=VALUE`, `-y DIR`, and `--top NAME` where supported. Upstream does not document a generic `-f` file-list option; expand a maintained file list through the project runner while preserving argument boundaries and order. `--exclude` passes selected constructs through and can reintroduce incompatibility with a Verilog-only destination.

Conversion targets supported synthesizable constructs, not arbitrary SystemVerilog simulation or assertion semantics. Preserve conversion diagnostics and generated output. Compile it using the destination frontend, then compare focused behavior or equivalence under the same parameters/reset/defines as the original. A parser accepting the output establishes syntax compatibility only.

If conversion fails, reduce the construct and distinguish invalid source from unsupported syntax. A downstream `read_verilog -sv` error is not explained merely by the file being Verilog-2005; inspect its actual remaining constructs and the diagnostic.

See [CLI notes](references/cli-cheatsheet.md), [failure diagnosis](references/error-recipes.md) and [upstream README](https://raw.githubusercontent.com/zachjs/sv2v/master/README.md).
