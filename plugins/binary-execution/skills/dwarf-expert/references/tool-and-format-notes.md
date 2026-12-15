# DWARF tools and interpretation

Check `llvm-dwarfdump --version` and `--help`, or the locally version-suffixed executable. Typical LLVM commands are `--debug-info`, `--debug-line`, `--name=<name>`, `--lookup=<linked-address>` and `--verify <file>`. Verify supported options before copying flags from another dwarfdump implementation. readelf's `--debug-dump=info` is an ELF fallback.

Use child DIEs for parameters/member layout and resolve modifier/type chains rather than expecting the complete type on one entry. Resolve abstract-origin/specification inheritance, handle cycles and omitted attributes. Loclists and range lists may describe different values/locations across optimized code; a single printed address cannot establish a variable's whole lifetime.

A stripped executable may use a build-ID/debuglink/split-DWARF companion. Validate that correspondence and relevant dwo identity. For Mach-O, inspect the actual object or matching dSYM rather than feeding it to an ELF-only parser. Runtime addresses may need relocation/load-bias adjustment; DIE offsets are not runtime program counters.

A producer string is evidence of only what it contains; infer build flags from maintained commands when possible. Structural verification is not a guarantee that a debugger can reconstruct every optimized value. For a precise format dispute, use the exact DWARF edition and the selected parser implementation.
