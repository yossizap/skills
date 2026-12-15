# GitHub Workflows

GitHub Actions failure diagnosis and PR review-comment workflows through gh.

## When to use

A selected PR/check failure or actionable review thread needs investigation or a requested fix.

## Skills

| Skill | Use for |
|---|---|
| [gh-fix-ci](skills/gh-fix-ci/SKILL.md) | Diagnose and fix requested GitHub Actions failures with gh, matching the PR commit, failing jobs and focused regression checks. |
| [gh-address-comments](skills/gh-address-comments/SKILL.md) | Resolve GitHub PR review threads with gh and implement the requested comment scope while preserving review context and concrete verification. |

## Usage

Example task: “Diagnose the failing Actions check for the selected PR revision.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Use gh with access to the selected host/repository. Posting, pushing and rerunning jobs follow the task authorization.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
