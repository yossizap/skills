---
name: Campaign Work
description: Use for work spanning multiple phases, multiple agents, parallel edits, or likely context resets; manages durable state, isolation, checkpoints, cleanup, and handoffs without imposing ceremony on small tasks.
---

Use this only when the work is genuinely long-lived or coordinated.

Create durable state only as needed:

- `.agent-work/plan.md` for the current objective, constraints, stages, and acceptance criteria.
- `.agent-work/journal.md` for material decisions, verified progress, failed approaches worth not repeating, unresolved questions, and next actions.
- `.agent-work/evidence/` for small persistent evidence needed by later agents.
- `.agent-work/research/` for non-deliverable research notes that must survive context turnover.

Do not turn the journal into a transcript. Prefer links, paths, commit IDs, commands, and concise conclusions over copied output.

Bing wu chang shi, shui wu chang xing. If repeated attempts fail for the same reason, record that reason and change the approach before dispatching another attempt.

Qiong ze bian, bian ze tong, tong ze jiu. A new wave should inherit what previous waves learned; never repeat an exhausted route merely because a fresh agent is available.

Use a worktree only when concurrent work can conflict, isolation materially lowers risk, or the user/repository already requests one. Prefer the harness's native worktree mechanism. Do not create nested or duplicate worktrees without need.

Commit checkpoints only when all of these are true: Git is in use; autonomous commits are permitted; the branch or worktree is owned by this task; the chunk is coherent; relevant verification has run; and no unrelated user changes would be captured. Otherwise do not commit.

Use clean commit messages that state the actual change. Do not produce generated-sounding essays, status chatter, or claims of tests in the subject.

Clean temporary files as work proceeds when their ownership and dispensability are certain. Never delete unknown files, user artifacts, caches whose ownership is unclear, or outputs needed for evidence. Prefer targeted cleanup to broad deletion commands.

Before handoff, leave the workspace understandable to a fresh agent: current state, verified evidence, unresolved risks, next action, and relevant paths. Remove stale process artifacts when they no longer serve future work.

If a repository-specific workflow proves repeatable across several real tasks, note it as a candidate skill. Do not create a permanent skill from a single workaround. Propose the smallest reusable workflow and let the user or repository policy decide whether it should become institutional knowledge.
