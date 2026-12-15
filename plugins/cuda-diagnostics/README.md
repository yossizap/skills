# CUDA Diagnostics

CUDA correctness diagnosis with NVIDIA Compute Sanitizer.

## When to use

GPU memory, initialization, shared-memory race or synchronization behavior is suspect.

## Skills

| Skill | Use for |
|---|---|
| [compute-sanitizer-diagnose-cuda-bugs](skills/compute-sanitizer-diagnose-cuda-bugs/SKILL.md) | CUDA memory, initialization, shared-memory race and synchronization diagnosis. |

## Usage

Example task: “Select the appropriate sanitizer for this kernel failure and interpret its evidence.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Use a supported Compute Sanitizer/toolkit/target and a reproducible workload. Its tool scope does not cover every CPU or GPU race.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
