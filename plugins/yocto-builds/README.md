# Yocto Builds

Yocto metadata selection, build-failure diagnosis and build-to-image traceability.

## When to use

A recipe/layer change or BitBake task failure needs investigation.

## Skills

| Skill | Use for |
|---|---|
| [trace-yocto-build](skills/trace-yocto-build/SKILL.md) | Trace a Yocto or BitBake change through active layers, recipe selection, deployed files and image contents across BSP releases. |
| [bitbake-debug](skills/bitbake-debug/SKILL.md) | Debug BitBake and Yocto build failures from task logs, run scripts, metadata expansion, packages, providers, rootfs errors, fetch/patch/configure/compile/install/package/image failures, and common QA messages. |

## Usage

Example task: “Trace the active recipe and inspect the failing do_compile task.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Use the selected build environment, layer revisions, task logs and matching local Yocto documentation.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
