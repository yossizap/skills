# LLM Kernels

CPU and CUDA kernels for the selected Hugging Face kernel ecosystem.

## When to use

The task targets that kernel-builder/runtime integration and its numerical/performance contract.

## Skills

| Skill | Use for |
|---|---|
| [cpu-kernels](skills/cpu-kernels/SKILL.md) | CPU/SIMD kernels within the Hugging Face kernel integration. |
| [cuda-kernels](skills/cuda-kernels/SKILL.md) | CUDA kernels within the selected Hugging Face runtime/build contract. |

## Usage

Example task: “Implement and compare a kernel within the existing kernel-builder contract.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Match the ecosystem ABI/build conventions, libraries and supported GPU/CPU. These are not universal replacement rules for all C++/CUDA projects.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
