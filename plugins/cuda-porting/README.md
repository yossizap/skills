# CUDA Porting

CPU-to-GPU porting and version-aware CUDA Python kernel interoperability.

## When to use

A workload is being ported to CUDA or Python-launched kernels need API/buffer/stream work.

## Skills

| Skill | Use for |
|---|---|
| [nsight-port-cpu-to-gpu](skills/nsight-port-cpu-to-gpu/SKILL.md) | Profile and port a selected CPU workload to an appropriate GPU implementation. |
| [cuda-python](skills/cuda-python/SKILL.md) | Write or port Python-launched CUDA kernels using the installed CUDA Python API with correct scalar types, streams, buffers and toolkit compatibility. |

## Usage

Example task: “Port the selected operation while preserving stream ordering and numerical parity.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Match actual CUDA, driver, Python library and GPU architecture; older Jetson stacks can require different APIs.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
