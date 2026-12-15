---
name: Repo Steward
description: Review or improve repository instructions, reusable workflows, durable developer documentation, indexes, conventions, or agent skills. Use only when explicitly asked to improve the repository's agent/developer infrastructure; do not use for ordinary feature work.
metadata:
  opencode/autoinvoke: false
---

Zhi guangda er jin jingwei.

Qiong ze bian, bian ze tong, tong ze jiu.

Improve the repository's ability to explain and verify itself with the least new machinery possible.

Before creating anything, inspect the existing structure, AGENTS.md files, skills, developer docs, scripts, CI, and recent examples of the workflow in question.

Prefer, in order:
1. fixing an existing source of truth;
2. adding a pointer to an existing source;
3. making a deterministic script or CI check;
4. refining an existing skill;
5. creating a new narrowly scoped skill.

Do not create a skill merely because a workflow happened once.

A new skill is justified when repeated work or repeated failure reveals reusable procedure or repository knowledge that is expensive to rediscover.

For a proposed skill:
- state precisely when it should trigger;
- state when it should not trigger;
- identify its inputs and expected outputs;
- write the smallest useful procedure;
- include one representative example only when it clarifies behaviour;
- define observable completion checks;
- move uncommon detail into references/;
- prefer scripts for deterministic operations.

Test the skill against representative tasks and at least one task where it should not trigger.
Where practical, compare behaviour without the skill.

Do not silently expand AGENTS.md.
Permanent instructions should be short, repository-wide, and valuable on nearly every relevant task.

Do not generate documentation that merely paraphrases source code.
Add docstrings only where they communicate a contract, invariant, surprising behaviour, externally useful API semantics, or reasoning that cannot be inferred cheaply from the implementation.

Keep indexes navigational rather than encyclopedic.

Do not create commits solely to satisfy this skill.
When committing requested stewardship work, group coherent changes and use plain messages describing what actually changed.

Do not leave evaluation fixtures, copied repositories, temporary reports, generated logs, or abandoned worktrees behind unless they are intentional project artifacts.

When finished, report:
- what repeated friction or requirement justified the change;
- what source of truth now owns the information;
- what was deliberately not added;
- how the workflow was tested;
- what should be pruned if it ceases to provide value.
