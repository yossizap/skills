# Tool Workflows

Stateful tool operations, MCP/CLI development and hardware qualification.

## When to use

The task builds or executes a service/tool workflow with explicit resource identity and result validation.

## Skills

| Skill | Use for |
|---|---|
| [package-offline-tool](skills/package-offline-tool/SKILL.md) | Stage a CLI or service for offline installation and prove it works on the target. |
| [create-mcp-app](skills/create-mcp-app/SKILL.md) | Add an interactive tool view with a usable text fallback for terminal clients. |
| [execute-stateful-tools](skills/execute-stateful-tools/SKILL.md) | Carry out multi-step MCP or structured API workflows with capabilities, explicit resource identities, plans, asynchronous runs, validation, and recovery. |
| [operate-hardware-lab](skills/operate-hardware-lab/SKILL.md) | Plan, execute, or maintain hardware-in-the-loop tests, labgrid fixtures, board bring-up, recovery, instrument measurements, and build-to-device qualification. |
| [qualify-fpga-image](skills/qualify-fpga-image/SKILL.md) | Qualify an FPGA image on hardware by tracing artifact identity through programming, restart, active-image verification and focused functional checks. |
| [cli-creator](skills/cli-creator/SKILL.md) | Build a CLI for an API or script with stable JSON, resource discovery, pagination and installable entry points. |
| [mcp-builder](skills/mcp-builder/SKILL.md) | Choose between MCP, a CLI and a skill, or build, extend, test and optimize an MCP server for bounded context, reliable operations and offline use. |

## Usage

Example task: “Build the focused MCP capability and test discovery plus a real bounded call.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Use the selected service/runtime/target and actual capabilities. Skills do not create external service connections or supply credentials.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
