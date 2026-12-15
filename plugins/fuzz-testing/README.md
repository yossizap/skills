# Fuzz Testing

C/C++ and Python fuzzing, harnesses, structured-input dictionaries and coverage obstacles.

## When to use

A selected parser/library needs a harness, a bounded campaign or coverage diagnosis.

## Skills

| Skill | Use for |
|---|---|
| [atheris](skills/atheris/SKILL.md) | Sets up and runs Atheris, the coverage-guided Python fuzzer built on libFuzzer. |
| [fuzzing-dictionary](skills/fuzzing-dictionary/SKILL.md) | Builds and applies fuzzing dictionaries so a fuzzer can produce the keywords, magic bytes, and tokens a target expects. |
| [aflpp](skills/aflpp/SKILL.md) | Sets up and runs AFL++ for multi-core fuzzing of C/C++ projects built with afl-clang-fast or afl-gcc-fast. |
| [fuzzing-obstacles](skills/fuzzing-obstacles/SKILL.md) | Patches past the barriers that stop a fuzzer making progress — checksum and hash verification, magic-value validation, time-based seeds, and other non-deterministic global state. |
| [harness-writing](skills/harness-writing/SKILL.md) | Designs and improves fuzzing harnesses for C/C++ and Rust. |
| [libfuzzer](skills/libfuzzer/SKILL.md) | Sets up and runs libFuzzer, the coverage-guided fuzzer built into LLVM, on C/C++ code that compiles with Clang. |
| [coverage-analysis](skills/coverage-analysis/SKILL.md) | Measures and interprets what a fuzzing campaign actually reaches, using llvm-cov, lcov, or a fuzzer's own coverage output. |

## Usage

Example task: “Build a libFuzzer harness for this parser and investigate the blocked coverage.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Use the chosen fuzzer/compiler/runtime and a relevant corpus. Installing these skills does not install every fuzzing engine.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
