---
name: modern-python
description: Configure Python packaging, linting, type checks and standalone-script dependencies while preserving the project runtime and existing tools.
---

> **Wēn gù ér zhī xīn** — 温故而知新

Check supported interpreters and project tooling before changing syntax, packaging or dependencies.

# Python project and tooling decisions

Use for creating/configuring a project, solving an environment/tooling problem or a requested migration. Read pyproject/config files, supported Python versions, lockfiles, CI and maintained commands first. Keep the existing dependency manager, formatter and type checker unless changing them is part of the task. A small code fix uses that project's existing checks.

For packaging, preserve the Python baseline, build backend, import/package layout, editable-install behavior, entry points and dependency groups. Select a minimal configuration for a new project rather than copying every possible lint/security rule. Fix runtime imports and the installed command, not merely a passing test import from the source directory.

For Conda and pip together, let the environment's pip section include `-r requirements.txt` from the documented working directory. Keep Python distribution metadata authoritative and check any exported list for drift. Avoid absolute paths, editable siblings and machine-specific channels in shared files. Verify the wheel outside the checkout in a clean environment.

For lint/type changes, distinguish formatting, correctness diagnostics, typing policy and target-runtime compatibility. Limit formatting and new-rule enforcement to the agreed scope. Ruff is a useful option where selected; mypy/pyright/ty and other established tools have different checks and stubs. None is an automatic replacement for another.

Use [project configuration](references/project-configuration.md) for pyproject/runner alignment and [offline dependencies and scripts](references/offline-dependencies.md) for locks, uv options and PEP 723 tradeoffs. Package/dependency installation requires the staged interpreter and assets available in that environment; do not assume a registry or let a convenience runner download a new Python silently.

Check the changed import/package entry point, relevant lint/type results and focused tests. Report the actual interpreter and installed module path when worktrees or environments could be mixed. Tool setup is not a mandate for routine dependency scanning or a full-project migration.
