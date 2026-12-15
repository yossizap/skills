# Kernel and compiler optimization

Profile the complete workload before selecting a hot leaf. Retain a callable
scalar or upstream reference with a declared bit-exact or numerical contract.
Exercise representative seeded inputs and meaningful boundaries: alignment,
offsets/tails, overflow, rounding/saturation, state reset, malformed input,
aliasing, and memory guards as appropriate.

Keep specialized kernels behind supported capability dispatch. Verify effective
code generation for the actual target and build options. ISA mnemonics, vector
width, register counts, occupancy, or fewer instructions are mechanism evidence;
they do not establish a complete-path speedup.

For GPU work, account for host preparation, transfer, launch, synchronization,
fallback, and device execution. Measure the supported size/batch/active-work
range, including crossover behavior. A kernel-only win can lose end to end.
Keep architecture/runtime-specific serialized artifacts tied to their target.

For emulation, bind guest binary, compiler, emulator revision/device/profile,
and settings. Use finite nonzero execution and host wall-time limits, expected
normal exit, fault checks, and independent output parity before timing.
Separate modeled guest cycles, diagnostic whole-run cycles, and host elapsed
throughput. Uncalibrated cycles cannot establish silicon timing, external-memory
contention, power, or real-time capacity. Check whether floating-point operations
are software emulated before describing a target's compute capability.

Do not generalize one selected leaf to an entire model, codec, or service.
After parity, compare both leaf and complete available path under matched
conditions and the declared retention policy.
