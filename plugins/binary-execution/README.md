# Binary Execution

Binary emulation, REA/Ghidra analysis, Wine execution, angr, DWARF and native debugging.

## When to use

A binary behavior, execution environment, debug metadata or native crash needs investigation.

## Skills

| Skill | Use for |
|---|---|
| [reverse-engineer-anything](skills/reverse-engineer-anything/SKILL.md) | REA binary/package/runtime investigations and evidence with Ghidra or other providers |
| [emulate-binary-function](skills/emulate-binary-function/SKILL.md) | Run or debug an isolated binary function under Unicorn with explicit loader mappings, ABI state, dependency models and bounded execution. |
| [run-windows-app](skills/run-windows-app/SKILL.md) | Install, launch or diagnose a Windows application under Wine or a Wine-based runner on Linux or macOS, using a reproducible prefix and a functional acceptance task. |
| [use-angr-analysis](skills/use-angr-analysis/SKILL.md) | Load a binary through the configured angr MCP server, inspect program state and run bounded CFG or symbolic path analysis with concrete replay. |
| [dwarf-expert](skills/dwarf-expert/SKILL.md) | Inspect or validate DWARF debug metadata, type layouts and line tables with dwarfdump, readelf or established parsing libraries. |
| [debug-native-process](skills/debug-native-process/SKILL.md) | Reproduce and diagnose native crashes or hangs with matching binaries, libraries, core files and scoped GDB/LLDB or record/replay evidence. |

## Usage

Example task: “Reproduce the binary failure and inspect its matching debug information.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Choose the relevant loader/runtime/debugger and exact binary/library identity. No single emulation or debugger skill proves physical target behavior.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
