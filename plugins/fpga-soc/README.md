# FPGA SoC Development

Migen gateware and official LiteX build, bring-up, CSR and LiteScope workflows.

## When to use

The task develops Migen logic or builds/debugs a LiteX design.

## Skills

| Skill | Use for |
|---|---|
| [litex-bringup](skills/litex-bringup/SKILL.md) | Bring up a LiteX SoC on a new or unfamiliar board, one layer at a time (clock, UART and BIOS, host bridge, DRAM, Ethernet, then the other peripherals), or check the same loop in simulation first. |
| [litex-build-and-load](skills/litex-build-and-load/SKILL.md) | Build a LiteX SoC (a LiteX-Boards target or a target script), check what it generates, read the build result and load the bitstream on the board. |
| [litex-csr-debug](skills/litex-csr-debug/SKILL.md) | Observe and debug a running LiteX SoC through its CSRs (control/status registers) and bus from the host, with litex_server, litex_cli --json or the litex_mcp tools, and add the status registers or counters that answer the next question. |
| [litescope-capture](skills/litescope-capture/SKILL.md) | Capture internal signals of a running LiteX SoC with the LiteScope logic analyzer (add a narrow probe to the target, rebuild, trigger, read the capture as data or VCD) through litescope_cli --json or the litex_mcp scope tools. |
| [litex-timing-triage](skills/litex-timing-triage/SKILL.md) | Triage a LiteX build that fails timing or fails in the toolchain: read the parsed reports (WNS/TNS, per-clock results, failing paths, utilization, errors), classify the failing paths (logic depth, clock crossing, I/O, congestion) and pick the fix in the Python design. |
| [develop-migen](skills/develop-migen/SKILL.md) | Develop and verify Migen-generated RTL with explicit widths, clock domains, module registration and generated-source inspection. |

## Usage

Example task: “Inspect generated gateware and its matched CSR map before a bounded board check.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Match the selected fork, generated CSR artifacts, target and build/runtime tools. MCP descriptions do not mean a LiteX server is configured here.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
