---
name: klee
description: Explore LLVM-bitcode paths with KLEE, design symbolic harnesses, inspect generated tests and replay concrete failures against native code.
---

> **Duō wén quē yí, shèn yán qí yú** — 多闻阙疑，慎言其余

Record which paths the run explored and replay a generated case before generalizing.

# KLEE symbolic execution

Use when a bounded function or parser needs path exploration and concrete test generation. KLEE executes LLVM bitcode; use the existing binary-analysis workflow for an arbitrary firmware or executable without a suitable bitcode build.

## Build a faithful harness

Identify KLEE, LLVM/Clang, runtime/libc and solver versions and compatible bitcode/target layout. Resolve source, flags, includes, defines and external dependencies. Mark only the relevant inputs symbolic with `klee_make_symbolic`; constrain them using justified API preconditions. Use separate `klee_assume` calls for independent conditions to avoid short-circuit lowering surprises. Preserve malformed-input paths when the interface accepts arbitrary bytes.

Keep the harness small enough to explore useful behavior. State symbolic buffer sizes, argument/file bounds and reset or global state. Unconstrained pointers are not a useful replacement for a properly allocated symbolic object. External-call policies, concrete library calls, stubs and symbolic environment models change the claim; preserve their settings.

Compile with a matching Clang and the project's KLEE headers/runtime. For a supported toolchain, a typical command is:

```sh
clang -I "$KLEE_INCLUDE" -emit-llvm -c -g -O0 -Xclang -disable-O0-optnone \
  examples/sign_harness.c -o sign.bc
klee --output-dir=run-positive --max-time=30s sign.bc
```

The [official function tutorial](https://klee-se.org/tutorials/testing-function/) explains the intrinsic and optimization interaction. Check actual release options in [the option guide](https://klee-se.org/docs/options/). Use a new output directory per run and preserve stdout/stderr and warnings.

## Interpret paths and tests

Inspect generated `.err` reports, `.ktest` files, statistics, completed/partial paths, external-call warnings and termination reasons. A successful process exit or absence of error files under a time limit does not prove the program correct. Path coverage is relative to the chosen harness and environment; unfinished states and concretized operations limit conclusions. Enable relevant supported compiler instrumentation when arithmetic/undefined-behavior checks are part of the goal.

Use `ktest-tool` to inspect the named symbolic objects and convert an interesting input into a maintained native regression. For supported runtimes, `KTEST_FILE` with `libkleeRuntest` replays a symbolic harness; `klee-replay` applies to supported POSIX-environment programs. Check runtime compatibility and replay the real component when possible, rather than claiming all replays use the same interface. See [auxiliary tools](https://klee-se.org/docs/tools/).

The [example](examples/sign_harness.c) has a correct and `BAD_VARIANT` implementation. A new setup should explore a valid control and expose the deliberately wrong zero case for the intended assertion. Preserve the exact test object and replay result.

## Deliver evidence

Record harness/source/bitcode identity, compiler/KLEE/runtime/solver, constraints, exploration budgets, path statistics, warnings, generated input and native result. Label an input as reproduced only after the relevant concrete execution. The skill does not install KLEE or promise support for arbitrary C++ libraries.
