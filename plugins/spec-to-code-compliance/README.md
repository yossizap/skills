# Spec To Code Compliance

Implementation comparison against the documentation that specifies it.

## When to use

A full requirements-to-code comparison is explicitly needed.

## Skills

| Skill | Use for |
|---|---|
| [spec-to-code-compliance](skills/spec-to-code-compliance/SKILL.md) | Check code against the documentation that specifies it - which requirements hold, which the code contradicts, which are absent, and what the code does that no document mentions. |

## Usage

Example task: “Compare the selected implementation against its versioned design requirements.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Bundled but disabled in this OpenCode installation because the upstream Workflow/Task adapter remains unavailable. Use a compatible host/adapter for the full workflow.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
