---
name: create-agent-skill
description: Create or substantially revise a reusable agent skill from a requested workflow, with precise routing, portable resources, and host checks. For verified lessons discovered in a completed session, use skill-extractor.
---

> **Xué rán hòu zhī bù zú, jiào rán hòu zhī kùn** — 学然后知不足，教然后知困

Try teaching the procedure on an unseen task. Where the learner must guess, supply the missing decision.

# Create an agent skill

A documented checklist or existing manual procedure is sufficient design input. Only choose `skill-extractor` when the requested skill derives from a verified session outcome. For project guidance without a new skill, use `maintain-technical-docs`.

## Establish the owner and job

Start from realistic requests the skill should handle. Check the maintained collection and host/project skill directories for an existing owner. Revise it when the trigger and procedure already belong there. Preserve the user's requested name, location, scope, and authorization. Use `skill-extractor` when the input is a verified lesson from a completed session. This workflow designs or substantially revises a reusable procedure from a requested job.

Define the expected result, non-obvious decisions, dependencies, evidence limits, and a stopping point. Keep optional advice distinct from hard requirements. A skill may guide work but does not expand the user's permissions or require a new approval ceremony for work already authorized.

If the same lookup recurs, put deterministic traversal in a tested project command. Teach when to use it, how to verify a hit and what a missing edge means. Avoid copying a changing symbol map into the skill.

## Draft for discovery and execution

Use a short lowercase hyphenated name. The `SKILL.md` frontmatter needs `name` and a description that names the task and its likely trigger. Make it distinguishable from adjacent skills without listing every possible keyword. Put common decisions in `SKILL.md`. Move substantial conditional detail into `references/` and link it at the point of use. Add scripts only for repeatable deterministic operations and assets only for material copied into outputs. Do not create empty scaffolding.

Start with [the portable starter](references/skill-starter.md), adapting or removing every placeholder. Use this collection's short pinyin, Hanzi, and English cue near the top. Write original, task-specific instructions that help a capable agent choose and verify an approach. Prefer a concrete example when it clarifies an important branch. Keep source credits in `SOURCE.md` and preserve imported licenses and notices. In this collection, place the canonical skill at `plugins/<bundle>/skills/<name>/`, then update the manifest, bundle and root catalogs, and `skills/<name>` compatibility symlink through the owning packaging workflow. Avoid duplicate skill copies.

## Check routing and behavior

Try natural triggers, explicit skill invocation, and near misses that should select a different owner or no skill. Check whether the skill activates, whether its instructions guide the process, and whether the output meets the task's independent success rule. Keep those three observations separate. Revise the description or instructions for demonstrated misses. Do not overfit a single prompt.

For example, “Create a reusable skill for reviewing generated API reference changes” should route here. “We just verified a tricky API generation failure and preserve the lesson” should route to `skill-extractor`. An ordinary request to update the API reference should route to the documentation owner.

Validate frontmatter, links, and any scripts. For a collection change, run `python3 scripts/validate-skills.py` and focused checks from the repository root. Where the relevant host is available, verify discovery in Codex, OpenCode, Oh My Pi, and Claude Code using their effective skill registries after a dry-run or isolated install. Record which hosts were actually exercised. A valid folder alone does not prove host loading or behavior. Stop after the checks proportionate to the skill's impact and report the path, routing evidence, and remaining limits.

For portable metadata and optional local `skills-ref` validation, see the [Agent Skills format](references/agent-skills-spec.md).

## Product-distributed skills

Separate installed consumer workflows from checkout-only contributor procedures. State compatible product versions. Discover volatile capabilities from the installed interface. Exercise an example outside the source tree, then remove a capability and change a boundary value. Verify the skill detects unsupported behavior even when all documentation links resolve.
