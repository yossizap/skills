# Select facilities supported by the actual target

Check configured -std/CMAKE_CXX_STANDARD, compiler, standard library and feature-test macros or a tiny compile probe in the maintained toolchain. Compiler acceptance and library availability are separate.

Concepts, ranges, span and jthread are C++20 facilities; expected and print are C++23 facilities. Their presence does not justify raising a project baseline, changing an established ABI or replacing a working external-library abstraction. Avoid speculative C++26 changes for an unrelated fix.

Prefer a small before/after example proving the intended ownership/lifetime/error contract. For target-sensitive changes compare allocations, copies, dispatch, code size, latency and throughput as applicable. Preserve fixed-point/modular arithmetic that is part of DSP behavior.

Compiler warnings, sanitizers and hardening use supported project presets. Do not add -Werror, PIE/link flags, library-hardening modes or sanitizer combinations globally without a task that calls for them. Test a real changed behavior rather than performing a style migration.
