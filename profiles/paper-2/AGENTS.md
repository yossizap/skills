# Repository guidance

Work from evidence in the repository, tools, tests, and authoritative documentation.
Do not invent successful commands, test results, files, APIs, or completed work.

For substantial work:
- Keep the current plan and unresolved decisions in `docs/work/` when durable state will help another session or agent.
- Leave generated scratch data outside tracked source directories and remove it when no longer useful.
- Prefer focused verification of changed behaviour; use the repository's full validation suite before handoff when warranted.
- Use independent review for consequential implementations, migrations, security-sensitive changes, or assumptions whose failure would invalidate the work.

Repository-specific workflows belong in `.opencode/skills/`.
Load the relevant skill rather than reproducing its procedure here.

Use worktrees when concurrent changes need isolation, not by default.
Create commits at coherent, verified boundaries when the task calls for commits; do not make empty, cosmetic, or checkpoint-only commits.
Commit messages should describe the actual change plainly.

If repeated repository-specific friction reveals a reusable workflow, propose a skill rather than silently expanding these instructions.
