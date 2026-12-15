# Jetson Workflows

Jetson runtime diagnostics, codec pipelines and image clock policy.

## When to use

The task targets the actual JetPack/L4T runtime, selected codec path or requested BSP policy.

## Skills

| Skill | Use for |
|---|---|
| [jetson-diagnostic](skills/jetson-diagnostic/SKILL.md) | Collect and interpret a read-only Jetson identity, memory, thermal, power and process snapshot with explicit unavailable fields. |
| [jetson-memory-audit](skills/jetson-memory-audit/SKILL.md) | Measure Jetson memory pressure and compare matched before/after observations without confusing page cache, GPU allocations and free memory. |
| [jetson-video-setup](skills/jetson-video-setup/SKILL.md) | Establish the actual Jetson codec software surface, versions, sample provenance and build/runtime readiness using staged local assets. |
| [jetson-video-capability](skills/jetson-video-capability/SKILL.md) | Reconcile Jetson codec format support from the selected live API, matching sample operation and exact product/version documentation. |
| [jetson-video-recipe](skills/jetson-video-recipe/SKILL.md) | Specify a reproducible Jetson codec operation or comparison with explicit format, surface, buffer and control mappings. |
| [jetson-video-pipeline](skills/jetson-video-pipeline/SKILL.md) | Run and validate a selected Jetson video encode/decode or transcode pipeline with correct buffer lifetime, synchronization and output checks. |
| [jetson-video-benchmark](skills/jetson-video-benchmark/SKILL.md) | Measure Jetson codec throughput, latency, resource use or output quality under a matched explicit workload and software surface. |
| [jetson-customize-clocks](skills/jetson-customize-clocks/SKILL.md) | Change Jetson BSP clock policy at image-build time using the exact SoC/SKU source and verified DTB or boot-policy outputs. |

## Usage

Example task: “Resolve the installed codec surface and compare a bounded, validated workload.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Match model/SoC/software and local assets. Read-only helpers do not change caches/services; no live hardware qualification is implied by import.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
