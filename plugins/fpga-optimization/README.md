# FPGA Builds and Optimization

Offline ISE/Vivado builds, resource optimization and timing closure.

## When to use

A selected FPGA build, footprint or timing path needs implementation evidence.

## Skills

| Skill | Use for |
|---|---|
| [optimize-ise-footprint](skills/optimize-ise-footprint/SKILL.md) | Measure and improve FPGA LUT, slice, BRAM or DSP use in Xilinx ISE builds, preserving functional behavior and target timing through matched reports. |
| [build-ise-offline](skills/build-ise-offline/SKILL.md) | Build, simulate and implement FPGA designs with offline Xilinx ISE, including external synthesis and hierarchical netlist integration. |
| [build-vivado-offline](skills/build-vivado-offline/SKILL.md) | Build and diagnose offline Vivado projects with reproducible source, constraints, generated IP and implementation evidence. |
| [fpga-timing-closure](skills/fpga-timing-closure/SKILL.md) | Diagnose FPGA timing failures and evaluate RTL, pipeline or constraint changes using actual setup, hold and clock-coverage reports. |

## Usage

Example task: “Compare resource/timing reports for the selected FPGA change.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Match tool release, part, source/IP and constraints. Batch/OOC details are references under the single Vivado build skill.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
