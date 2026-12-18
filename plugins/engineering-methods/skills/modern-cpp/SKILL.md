---
name: modern-cpp
description: Choose C++ ownership, lifetime and interface idioms when designing or deliberately modernizing code within its supported standard and ABI.
---

> **Wēn gù ér zhī xīn** — 温故而知新

Check the supported dialect, ownership rules and binary boundaries before adopting a newer idiom.

# C++ idioms within the project contract

Resolve the project's C++ standard, compiler and standard-library versions, ABI, allocation/exception/RTTI policies and target before choosing an idiom. Use the maintained compiler/linter and build presets. A local fix does not authorize a language-version bump, ownership redesign or new hardening policy.

For builds consumed elsewhere, use small explicit targets, target-scoped requirements and standard dependency discovery. Accept prefixes and cross toolchains from the caller. Keep source and generated paths distinct. Use relative install destinations and separate build and install include paths. Avoid global flags, opaque macro layers and Make wrappers that reproduce the build graph. Check a separate consumer against a staged install without sibling checkouts or developer paths.

Focus on ambiguous ownership, lifetime, invalidation, unchecked narrowing and error paths. Distinguish owning pointers from observers: unique ownership may fit `unique_ptr`, shared ownership requires an actual shared lifetime, and raw pointers/references can express a valid borrowed view. Check custom deleters, C APIs and allocator boundaries. A view into a temporary remains dangling even when represented by span/string_view.

For interface design, select concepts, span, expected, jthread or other facilities only when the actual project/compiler/library supports them and they preserve the required behavior. Thread auto-joining changes shutdown timing; ranges can carry borrowed-lifetime and evaluation costs. Measure an optimization claim on the target.

Use [the idiom decision reference](references/idiom-decisions.md) for ownership, error handling, narrowing and concurrency choices, and [feature selection](references/feature-selection.md) for implementation checks. These complement ordinary change review rather than requiring a separate audit. Check only the affected correctness/performance claims and existing project gates.
