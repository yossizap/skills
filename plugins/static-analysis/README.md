# Static Analysis

Targeted CodeQL/Semgrep analysis and SARIF processing.

## When to use

A selected semantic/pattern query or existing scanner result needs investigation.

## Skills

| Skill | Use for |
|---|---|
| [codeql](skills/codeql/SKILL.md) | Run a requested scoped CodeQL dataflow or bug-pattern analysis using a matched source database, local query packs and concrete finding triage. |
| [semgrep](skills/semgrep/SKILL.md) | Run or refine a targeted local Semgrep rule for a known code pattern, or perform an explicitly requested scan with selected staged rules. |
| [sarif-parsing](skills/sarif-parsing/SKILL.md) | Read, compare and deduplicate existing SARIF results with inherited rule severity, stable finding identity and preserved scan completeness. |

## Usage

Example task: “Calibrate the known-bug rule and triage the saved results.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Use local scanner/query packs when scanning. SARIF processing alone does not launch scans or establish scan completeness.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
