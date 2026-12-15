---
name: run-windows-app
description: Install, launch or diagnose a Windows application under Wine or a Wine-based runner on Linux or macOS, using a reproducible prefix and a functional acceptance task.
---

> **Shì yīn yú shì, ér bèi shì yú shì** — 事因于世，而备适于事

Match the application's architecture and runtime to the prefix. Change one dependency at a time.

# Run windows app

## When to use

A Windows application needs to be installed, launched or diagnosed on a Linux or macOS host.

## Prerequisites

The executable or installer, an identified Wine runner/prefix and a functional task with expected output.

## Workflow

Identify the application version, PE machine type, native or managed runtime, required interfaces and the real task to complete. Inspect imports, supplied redistributables and application manifests. Record the installed Wine build, host architecture and any CPU translation layer separately.

Locate the intended WINEPREFIX and runner. Preserve an existing working prefix. For a new application use a dedicated prefix and the architecture supported by the installed runner. A 32-bit executable may run through WoW64 in a 64-bit prefix. A win32-only prefix is conditional on the Wine build and application; changing WINEARCH cannot convert an existing prefix.

Reproduce the first actionable failure with a retained log. Use the matching runner's WINEDEBUG channels and winedbg for a crash. Distinguish an unresolved import or CLR activation error from a graphics or device failure. A fixme message alone does not establish the cause.

Install the exact evidenced dependency into that prefix, preferably from the application's supplied or pinned offline redistributable. Select the actual target .NET version instead of installing increasing runtime versions by trial. Change a DLL override or registry setting only when the trace and required behavior justify it. Record package versions and the change so the environment can be reproduced.

Retest the requested workflow, such as opening an input, completing a calculation and exporting a valid output. Check result contents and application exit. A launch-only check leaves task completion unverified. For a missing Windows driver or service interface, identify the requirement and evaluate a supported VM or real system.

Use the installed Wine manual and runner documentation for version-specific prefix and diagnostic behavior. The reviewed generic wine-exe-fix skill contributed the prefix/dependency/functional-test sequence. Its unconditional win32 rule and staged runtime installation were excluded.

For wrapper/bottle identity, graphics backend failures or a device that the application cannot detect, read [runner and device branches](references/runner-and-device-branches.md). Use only the branch relevant to the observed failure.

## Expected output

Record the runner and prefix, failure evidence, dependency changes and result of the requested application task.

## Limitations

An application-specific compatibility result requires its input, output and runtime.

## References

The [retained Wine 5.0 manual](references/wine-5.0.man) documents the inspected host. Use the installed runner’s own manual when its version differs.
