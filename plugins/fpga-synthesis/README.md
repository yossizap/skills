# FPGA Synthesis

Yosys synthesis, SymbiYosys tasks and sv2v translation.

## When to use

The task needs selected frontend/mapping behavior, an RTL property or supported dialect conversion.

## Skills

| Skill | Use for |
|---|---|
| [yosys](skills/yosys/SKILL.md) | Synthesize and inspect RTL with Yosys, select supported frontends and target mappings, and check netlist equivalence. |
| [sby](skills/sby/SKILL.md) | Run SymbiYosys bounded checks, proofs and covers with explicit assumptions, clock models, solver identity and trace review. |
| [sv2v](skills/sv2v/SKILL.md) | Translate supported synthesizable SystemVerilog into Verilog-2005 while preserving compilation inputs and checking downstream behavior. |

## Usage

Example task: “Translate the selected RTL and check the resulting implementation/property.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Check local tool/frontends/solver versions and staged dependencies; do not assume every package has the same plugins.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
