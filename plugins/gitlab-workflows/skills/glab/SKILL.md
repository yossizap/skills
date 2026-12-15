---
name: glab
description: Use the GitLab glab CLI for issues, merge requests and CI/CD, including command-specific flags, project identity, log retrieval and GitLab CI configuration validation with rules, includes and needs.
metadata:
  source-project: gitlab-org/cli
  source-path: internal/commands/skills/bundled/assets/glab
---

> **Zhī suǒ xiān hòu, zé jìn dào yǐ** — 知所先后，则近道矣

Resolve the GitLab host, project and pipeline before interpreting a job log or changing a merge request.

# GitLab CLI

Use `glab` for requested GitLab CLI work. Establish the intended GitLab instance, project and branch/MR identity; use its installed command help when version-specific options matter. A GitLab MCP or existing API workflow can be used directly when it already serves the request.

For pipeline edits or missing jobs, [validate the GitLab CI graph](references/validate-gitlab-ci.md).

Common paths:

- Issues, merge requests or CI state: retrieve the exact object and relevant discussion/log, preserving the project context.
- CI diagnosis: inspect the failed job and its actual revision; distinguish job retry from whole-pipeline retry.
- Publishing or updates: perform the requested mutation only against the intended object and branch/commits. Push when the intended source commits need publishing; do not force a new push merely to open an MR against an existing remote branch.

Read [command patterns and flag differences](references/glab-commands.md) for the selected operation, particularly description files, comments, multipart uploads and CI log retrieval. For an MR review needing inline locations or earlier-thread comparison, read [MR review guidance](references/mr-review.md). Keep review drafts in the response unless a file or publication is requested. Do not load the entire command catalog before an unrelated GitLab MCP read.
