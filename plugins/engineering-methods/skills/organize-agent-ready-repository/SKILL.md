---
name: organize-agent-ready-repository
description: Organize a maintained repository so humans and coding agents can find its owner, current contracts, task procedures, examples, and verification paths without mistaking temporary evidence for policy. Use for repository guidance and documentation structure changes.
---

> **Gāng jǔ mù zhāng** — 纲举目张

Give the root a short map. Put commands and exceptions where the affected work happens.

# Organize an agent-ready repository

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

Keep local skills for reusable procedures whose trigger, prerequisites, steps, and evidence limits are clearer than prose in an agent file. Provide a representative example when it helps someone execute or verify a task. Mark examples as examples and keep their inputs available.

When instruction files have accumulated, optionally audit a focused set against the current checkout. Verify cited commands with safe checks in scope, check for conflicting rules and non-obvious exceptions, and rewrite vague advice as observable actions. Keep the audit proportional to the task.

Separate current contracts from dated experiments, incident records, and acceptance evidence. Give current behavior a stable path and owner. Date retained observations and identify the version, environment, and authority they describe. A historical plan or passing log must not silently become the current contract. Scratch plans and generated runs may live in ignored locations. Version plans that people must hand across phases or contexts. Track the decision and rationale in the owning document, with links to retained evidence when appropriate.

## Verify discovery

Check the path with matched human and agent tasks. Ask each to locate the owner, current rule, example, and smallest meaningful verification from the same starting point. Confirm that commands and links work in the supported checkout and that a local skill can be discovered without loading unrelated material. Use observed confusion to revise the entry path, then stop when the representative tasks are navigable.

**Worked example**

A deployment recipe appears in a dated report and three command copies. Put the current recipe in the deployment guide linked from the root index. Keep the report as dated evidence with image and target identity. Point from root `AGENTS.md` to a board-specific safety restriction in the board subtree, then check agent starts at root and inside that subtree. Put a repeated qualification sequence in a local skill. A reviewer should find the active recipe and check without reading the old report first.
