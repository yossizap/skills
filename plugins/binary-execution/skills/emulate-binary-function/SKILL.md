---
name: emulate-binary-function
description: Run or debug an isolated binary function under Unicorn with explicit loader mappings, ABI state, dependency models and bounded execution.
---

> **Gōng yù shàn qí shì, bì xiān lì qí qì** — 工欲善其事，必先利其器

Inspect maintained tools and working implementations before replacing them.

# Emulate binary function

## When to use

A concrete function result, state transition or trace is needed from a foreign binary.

## Prerequisites

The binary, loader mappings, target ABI, explicit dependency models and a Unicorn build supporting the selected ISA.

## Workflow

Use when the question concerns a concrete function result or trace. Record architecture, mode, endianness, binary digest, load base, file offset and virtual entry address. Derive mapped segments and permissions from the executable loader, including zero-initialized data and relocations. Raw mapping is appropriate only when the supplied input is actually a raw blob with a known address convention.

Initialize stack alignment, arguments, return address, callee-saved state and required global/TLS data according to the target ABI. Use a return sentinel and finite instruction and elapsed-time budgets. A sentinel return, a fault and budget exhaustion are distinct outcomes.

Read imports before choosing stubs. Model the data and state that each dependency actually affects. Record each stub and assumption. An unmapped access should stop and identify the address and access type. Add a mapping only when a real segment, supplied buffer or documented device region accounts for it. Returning success from a lock, allocator or syscall changes the modeled environment and needs to be visible in the result.

Prefer bounded block hooks and targeted memory hooks. Keep a trace window around the first divergence. Compare the output, side effects and preserved ABI state with a trusted implementation or captured reference. Report unsupported instructions and unknown state as unresolved. Emulated execution timing does not establish board timing.

The inspected rev-unicorn-debug candidate contributes an ABI and hook checklist. Its raw-first loader rule and automatic page creation were replaced by the loader and fault-accounting rules above. Read the [official Unicorn tutorial](https://www.unicorn-engine.org/docs/tutorial.html) for the API of the installed version.

## Expected output

Report initial state, output and side effects, reached return sentinel, stop reason, budgets and modeled dependencies.

## Limitations

Missing state, a stubbed dependency and instruction support constrain the result.
