---
name: cbmc
description: Check bounded C/C++ properties with CBMC using explicit input contracts, loop-unwinding checks, counterexamples and native regression replay.
---

> **Zhī zhī wéi zhī zhī, bù zhī wéi bù zhī** — 知之为知之，不知为不知

State the unwind bound and check that the harness can reach the assertion.

# Bounded C/C++ checking with CBMC

Use for a concrete arithmetic, indexing, parser, state or local API invariant where the implementation can be translated by the selected CBMC version. Find the project's maintained harness before creating one. Ordinary edits keep their proportionate build/lint/test workflow unless a scoped property warrants bounded checking.

## Define the target and environment

Record source revision, selected function, compiler/CBMC version, language dialect, machine model, includes/defines, inputs and property. Match target integer widths, endianness and compile-time configuration. Confirm C++ frontend/library support for the actual code. A reduced C model needs a separate correspondence argument to the shipped C++ implementation.

Declare nondeterministic inputs and constrain only the documented API/environment contract. Preserve input validation when malformed input is part of the interface. Mark hardware, OS, allocator and external-function stubs explicitly; a stub that always succeeds can remove the behavior being investigated. Add a reachable witness or coverage check to distinguish a valid contract from contradictory assumptions.

## Run a scoped check

```sh
cbmc examples/bounded_sum.c --function main --bounds-check --pointer-check \
  --signed-overflow-check --unwind 6 --unwinding-assertions --trace
```

Resolve flags against `cbmc --help` for the chosen release. `--show-properties` identifies obligations. Select arithmetic checks that match the contract: intentional unsigned modular arithmetic is not automatically a defect, while undefined signed overflow needs explicit treatment. Do not disable a check merely to obtain success.

Choose unwind bounds from every loop/recursion path and inspect the unwinding assertions. A failure to unwind completely is an incomplete bound, not automatically a functional bug. A bounded result, finite-domain exhaustive result and general proof require different claims. Resource limits and solver errors leave obligations unproved.

Inspect the violated property and trace, including which assumption enabled the path. For a new harness, run a positive control and deliberately faulty implementation and verify the intended assertion is responsible. Replay a meaningful counterexample as a native regression against the actual maintained implementation when possible.

## Deliver evidence

Retain harness, original source/configuration identity, assumptions, property list, bounds, machine model, command, tool version and trace/result. Report failed, passed and unproved obligations separately; an empty property list is not success. Automated checks must distinguish verification failure from usage, frontend or solver errors.

The [worked example](examples/bounded_sum.c) has a four-element input contract and a `BAD_VARIANT` off-by-one control. See [official tutorial](https://diffblue.github.io/cbmc/cprover-manual/md_cbmc-tutorial.html) and [property checks](https://diffblue.github.io/cbmc/cprover-manual/md_properties.html). The skill contains no CBMC executable; use the owning offline toolchain.
