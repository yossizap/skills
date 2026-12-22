---
name: organize-agent-ready-repository
description: Organize a maintained repository so humans and coding agents can find its owner, current contracts, task procedures, examples, and verification paths without mistaking temporary evidence for policy. Use for repository guidance and documentation structure changes.
---

> **Gāng jǔ mù zhāng** — 纲举目张

Give the root a short map. Put commands and exceptions where the affected work happens.

# Organize an agent-ready repository

For a new project, cross-build or external consumer, use [portable builds](references/portable-builds.md) to choose a development environment, a clean test and an installed-package check. Keep shared skills and personal routing in the host unless the project explicitly distributes them. Keep project rules in one short AGENTS.md. Use a thin host adapter such as `@AGENTS.md` in CLAUDE.md when needed. Prefer inline Mermaid for a quick architecture overview unless the project specifies another format.

Begin with the requested deliverable and current checkout. Borrow the procedure from an example only when the same problem exists here. Derive paths, commands and environments from this project. Check the documented starting path as a new consumer would.

When setup selects external skills or tool groups, run the documented installer in preview mode from the stated revision. Compare the selected groups and destination with the repository's stated choice. If that choice is unresolved, leave it explicit; installing every group is not a substitute. For offline setup, check that the documented command accepts staged dependencies and works without network access.

## Make recurring work executable

When people or agents keep reconstructing a command, copying output between steps or answering the same predictable prompts, look for an existing task runner first. Extend it when the inputs and expected outcome are stable. Keep one-off exploration in the session.

Give the operation one documented command. Accept changing inputs as flags or a small fixture. Validate required inputs before writes, offer a noninteractive path and stop at real judgment calls. Resolve paths from a known root. Support local dependencies and report missing versions or assets without silently fetching substitutes.

Return a short result, exit status and paths to full logs. Keep raw evidence out of the prompt until a failure needs it. Test a known success, a deliberate failure and a repeat run from a clean checkout. Document the working directory, expected effects and recovery alongside the command. Point the root guide there once.

When people repeatedly trace the same relationships, give them a query by stable ID. Document one example, the authoritative input, where traversal stops and how to refresh it. Keep generated indexes outside the source tree. Use `build-project-index` if maintaining the lookup will cost less than repeating the investigation.

## Start from tasks

Pick a few tasks a newcomer needs to complete. Trace each from the root README to the relevant source, build command, example and test. Put those links before lengthy setup instructions. Use `navigate-project` to explore an unfamiliar tree and `maintain-technical-docs` for routine updates.

## Make entry points short

Explain what the project does, how to run a small check and where to find the full guide. Add a directory README where build steps, responsibilities or workflows change. Link to the source of each rule. Skip empty templates in leaf folders.

A compact task map can point to the next action:

| Task | Owner | Check |
|---|---|---|
| Change frame validation | `src/frame/` and the wire contract | `tests/test_frame.py` |
| Compare throughput | `bench/` and `run-reproducible-benchmark` | Maintained matched-workload runner |

Replace illustrative paths with real repository paths and commands. Link from a task to its producer, consumer, fixture, and verification command when those details matter.

## Scope instructions and evidence

Use root `AGENTS.md` only for the few executable rules needed from any launch location. Link to the owning guide for explanation, examples, and procedures. Put detailed exceptions near the subtree they govern, and point to critical nested restrictions from the root. Codex loads an instruction chain for the launch working directory. A root-launched agent may not see a nested `AGENTS.md` before entering that subtree. Verify both root and subtree starts for critical restrictions. Avoid repeating full policy in every directory or making task-specific rules global.

If a documented command and example cover the task, stop there. A team using shared skills does not need a local copy or a new skill that repeats the command. Keep local skills for reusable procedures whose trigger, prerequisites, steps, and evidence limits are clearer than prose in an agent file. Provide a representative example when it helps someone execute or verify a task. Mark examples as examples and keep their inputs available.

When instruction files have accumulated, optionally audit a focused set against the current checkout. Verify cited commands with safe checks in scope, check for conflicting rules and non-obvious exceptions, and rewrite vague advice as observable actions. Keep the audit proportional to the task.

Separate current contracts from dated experiments, incident records, and acceptance evidence. Give current behavior a stable path and owner. Date retained observations and identify the version, environment, and authority they describe. A historical plan or passing log must not silently become the current contract. Scratch plans and generated runs may live in ignored locations. Version plans that people must hand across phases or contexts. Track the decision and rationale in the owning document, with links to retained evidence when appropriate.

## Verify discovery

Check the path with matched human and agent tasks. Ask each to locate the owner, current rule, example, and smallest meaningful verification from the same starting point. Confirm that commands and links work in the supported checkout and that a local skill can be discovered without loading unrelated material. Use observed confusion to revise the entry path, then stop when the representative tasks are navigable.

For a worked example, see [Resolving conflicting deployment instructions](references/worked-example.md).

## Consumer and contributor paths

Link the root README to a task-first examples index with prerequisites, commands, observable output and cleanup. Keep source-only maintenance instructions separate. Trace one operation from adapter through orchestration to computation and storage. Forbid a computation module importing its CLI or renderer when it must run headless. Test that boundary and the installed import instead of prescribing a directory tree.

For a Python package with a `core/` subtree, try `python3 boundary.py path/to/package` from this skill. The [example check](boundary.py) reports direct absolute and relative imports of the package's `cli` or `views` from `core`. Move rendering into the adapter and pass plain data out of computation. Adapt the rule to actual owners. Dynamic imports, re-exports and transitive paths need a graph check or runtime test.
