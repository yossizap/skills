# Bound a useful campaign

Measure the unmodified focused tests first. Select important operators and sites, estimate candidate count times relevant test runtime, and set a task-appropriate budget. Cache only artifacts the mutation runner invalidates correctly; a stale executable can make every mutation survive. Confirm that a changed function is actually rebuilt and loaded.

Choose the existing supported tool. For LLVM/C++ workflows such as Mull, compiler/plugin/runtime compatibility and instrumented build options matter. For Python, identify the tested installed module, runner and source under mutation. mewt/muton commands and canonical language/operator labels are specific to their actual version; use local help before choosing them.

Use isolated work/build state. Keep test selection, per-mutant timeout, baseline variability, tool version, operators and skipped targets. An elapsed-time or process-error outcome is inconclusive, not a killed mutant. Saved analysis does not require installing a new mutation engine.
