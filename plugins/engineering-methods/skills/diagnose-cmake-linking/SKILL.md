---
name: diagnose-cmake-linking
description: Diagnose CMake configuration, cross-compilation, linking, ABI and installed-library selection using the actual build and loader evidence.
---

> **Wù yǒu běn mò, shì yǒu zhōng shǐ** — 物有本末，事有终始

Trace the failing symbol through the actual link command to the target that should provide it.

# CMake, link and ABI diagnosis

Identify source revision, generator/preset, build configuration, compiler/toolchain file, sysroot, target architecture, standard library and install prefix. Inspect CMakeCache, configure logs and the real compile/link commands. Reusing a cache after a toolchain or ABI change can preserve the wrong selection; use a fresh scoped build rather than clearing shared state.

Separate configure discovery, compilation, static link, dynamic loading and runtime interface behavior. Check imported targets and transitive include/definitions/link interfaces before adding global include/link flags. For cross builds, host generators and target libraries have different discovery roots; never execute a target probe on the host unless the maintained toolchain provides the correct emulator.

For symbol/link failures inspect symbol spelling, visibility, archive order, missing objects, language linkage and target ABI. For runtime failures inspect the actual loaded path and dependency chain with format-appropriate tools: readelf/nm/objdump and loader diagnostics for ELF, otool for Mach-O, dumpbin/loader tooling for PE. Do not equate build-tree success with installed-package discovery.

Check build/install RPATH/RUNPATH and library search precedence before changing LD_LIBRARY_PATH globally. A mismatched C++ standard library, compiler ABI, Python extension ABI or exception/allocator boundary can survive a successful link. Test a minimal consumer from the intended installed environment.

Use [the CMake toolchain manual](https://cmake.org/cmake/help/latest/manual/cmake-toolchains.7.html) and [install RPATH](https://cmake.org/cmake/help/latest/prop_tgt/INSTALL_RPATH.html) for release-specific details, checking the installed CMake help when it differs. Report the failed stage, selected inputs, evidence for the fix and the actual installed/runtime check.
