# Interpret survivors

Keep killed, survived, invalid/uncompilable, infrastructure error, timeout and skipped populations distinct. A mutation score needs the denominator and treatment of equivalent/unresolved mutants stated. Do not compare scores across different operator/target populations as if they were one experiment.

For a survivor, ask whether execution reached the changed operation, whether its value affects an observed result, and whether the test distinguishes the intended behavior. Test signed negative values, zero, boundaries, overflow policy, error paths and reset/state where relevant.

For unsigned x without side effects, `x > 0` and `x != 0` agree; for signed x they can differ on negatives. `x >= 0` is tautological for an unsigned value, but deleting evaluation of a side-effecting expression can change behavior. C/C++ UB, floating-point NaNs/rounding, volatile/atomic effects and aliasing matter. Python overloaded operators can have effects that a simple integer argument misses.

A lack of a distinguishing test is not a proof of equivalence. Preserve an equivalence argument or mark unresolved. A survivor shows the current tests tolerated the deliberate change, not that the original code is wrong. Confirm a separate source defect with its own feasible trigger before reporting it.
