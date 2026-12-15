# Knowledge Retention

Skill creation and extraction, verified lessons and maintained technical documentation.

## When to use

A reusable procedure or non-obvious result should survive the current task.

## Skills

| Skill | Use for |
|---|---|
| [derive-review-guidelines](skills/derive-review-guidelines/SKILL.md) | Turn historical MR or PR discussions into scoped review guidance backed by current code. |
| [create-agent-skill](skills/create-agent-skill/SKILL.md) | Design and test a new skill from requirements or examples. |
| [skill-extractor](skills/skill-extractor/SKILL.md) | Extracts reusable skills from work sessions. |
| [ce-compound](skills/ce-compound/SKILL.md) | Preserve a verified fix in a test, lint rule, standard or short note. Check existing notes against current code. |
| [maintain-technical-docs](skills/maintain-technical-docs/SKILL.md) | Create, revise, or audit technical guides, reference pages, engineering diagrams, and evidence-backed reports with clear source ownership and reproducible generated content. |

## Usage

Example task: “Capture the verified lesson and its reusable reproduction procedure.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Retain evidence and source ownership; use existing documentation before adding new process artifacts.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
