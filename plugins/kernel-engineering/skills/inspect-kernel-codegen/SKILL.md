---
name: inspect-kernel-codegen
description: Check compiled CPU, DSP or CUDA hot loops against a code generation hypothesis after establishing scalar parity.
---

> **Tīng qí yán ér guān qí xíng** — 听其言而观其行

Check what the compiler emitted for the path that actually runs.

# Inspect kernel codegen

## When to use

A measured optimization depends on dispatch, vectorization, spills or a particular compiled hot loop.

## Prerequisites

A parity oracle, the exact target build and a matching disassembler. CUDA inspection also needs the selected device image and compatible binary utilities.

## Workflow

Record the symbol, target, dispatch choice, compiler, options and executable identity. Check the selected function through its production signature against the reference with seeded inputs, varied alignment, lane boundaries, tail sizes and relevant rounding or saturation. Preserve state, canaries and declared numerical tolerances.

Inspect the linked symbol and reachable calls with the matching disassembler. Check the property the patch depends on, such as removing a fallback call or a spill from the inner loop. Allow equivalent instruction schedules. For device code retain the target cubin or fatbinary, ptxas resource report and SASS for the selected architecture. PTX alone leaves the final instruction selection open. For C64x qualify packet scheduling and software-float assumptions against the actual TI target or the pinned emulator.

Compare the selected leaf and end-to-end release workload separately. A new vector instruction can improve the leaf while the caller remains copy-bound. The offline differential kernel examples illustrate differential execution; VOLK illustrates architecture selection and profiling.

Select the instruction and calling-convention reference for the actual artifact from the architecture corpus. For Arm record AArch64 or AArch32/Thumb state, target features and procedure-call standard. Inspect register preservation, SIMD lane width, tail access and the actual dispatch branch. For x86 record bitness, ABI, enabled ISA and any operating-system state required by the selected vector path. Verify that baseline callers remain executable on the baseline CPU. For CUDA bind disassembly to the SM image selected at runtime, including JIT provenance if applicable. Use the target toolchain to decode object bytes and the target manual to interpret the result.

Exercise each supported dispatch implementation with the same fixture. Check callee-saved registers and guard boundaries when writing assembly. A byte-for-byte output match can still conceal a caller register clobber or a vector overread. Preserve distinct checks for semantic output, ABI conformance and memory access.

## Expected output

Record the selected symbol and dispatch, parity result, relevant disassembly and resource diagnostics, and leaf plus caller measurements.

## Limitations

Code shape alone cannot establish a speedup. Emulated cycles require their own calibration before a silicon timing claim.

## References

Read [sources and offline references](references/sources.md) for the applicable architecture, standard or API.
