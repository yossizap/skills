# Formal Modeling

TLA+/TLC, bounded C/C++ checks, LLVM symbolic execution and relational models.

## When to use

A concrete state, arithmetic, path or identity property warrants a selected checker/model.

## Skills

| Skill | Use for |
|---|---|
| [tla-plus](skills/tla-plus/SKILL.md) | Create, run, and verify TLA+ and PlusCal formal specifications. |
| [cbmc](skills/cbmc/SKILL.md) | Check bounded C/C++ properties with CBMC using explicit input contracts, loop-unwinding checks, counterexamples and native regression replay. |
| [klee](skills/klee/SKILL.md) | Explore LLVM-bitcode paths with KLEE, design symbolic harnesses, inspect generated tests and replay concrete failures against native code. |
| [alloy](skills/alloy/SKILL.md) | Model relational constraints, identities and ownership in Alloy, with explicit scopes, non-vacuity witnesses and counterexample interpretation. |

## Usage

Example task: “Check the scoped ownership invariant and retain a meaningful counterexample control.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Use the selected checker, solver/runtime and explicit assumptions/bounds. CBMC/KLEE and compatible Alloy Java runtimes remain separate prerequisites.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
