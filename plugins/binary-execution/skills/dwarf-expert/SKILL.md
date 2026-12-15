---
name: dwarf-expert
description: Inspect or validate DWARF debug metadata, type layouts and line tables with dwarfdump, readelf or established parsing libraries.
---

> **Xué ér bù sī zé wǎng, sī ér bù xué zé dài** — 学而不思则罔，思而不学则殆

Combine source knowledge with critical examination of assumptions.

# DWARF metadata inspection

Use for debug sections, DIE/type chains, line tables, address attribution or a debug-info parser. Runtime debugging and general disassembly use the existing debugger/binary workflows; DWARF absence is not evidence that the program lacks a function or type.

Identify file format/architecture, build ID, optimization/debug flags, DWARF version and executable-to-debug-file correspondence. Resolve split debug info, supplementary files and Mach-O dSYM/object files where applicable. Verify relocation/load addresses before mapping a runtime PC to linked addresses. Do not infer producer options or DWARF defaults solely from a compiler's age.

Check which dwarfdump implementation is installed and its help; LLVM and libdwarf flags differ. With LLVM tools, use narrow `--debug-info`, `--debug-line`, name/address lookup and `--verify` where supported. A DIE offset and a program address are different keys. Accelerator name lookup can miss entries; use the implementation's exhaustive search or library traversal when needed.

Prefer pyelftools for suitable one-off ELF queries or an existing format-aware library. Resolve `DW_AT_abstract_origin`/`DW_AT_specification` attributes and type modifier chains with cycle/missing-reference handling. Optimized-out values, inlining, location lists and discontiguous ranges need their own interpretation; a missing DW_AT_name or one absent location is not automatically corrupt metadata.

Read [tool and interpretation notes](references/tool-and-format-notes.md) for commands and parsing decisions. Use the exact DWARF specification edition or selected implementation when resolving format details offline. Report structural verifier results separately from symbol usability and runtime correctness. Keep binary/debug-file identity and the specific DIE/range or line evidence with the conclusion.
