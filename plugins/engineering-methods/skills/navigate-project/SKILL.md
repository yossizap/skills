---
name: navigate-project
description: Find where a feature lives, which instructions apply and how to build and test it in an unfamiliar repository or workspace.
---

> **Wù yǒu běn mò, shì yǒu zhōng shǐ** — 物有本末，事有终始

Start at a working entry point and follow the path to the code that owns the behavior.

# Navigate a project

Read applicable `AGENTS.md` first. If the user gives an exact project, path, ID,
or symbol, query that target directly. Use a native structured-data query for a
named record or relation. For source symbols, use an existing index or a narrow
search with bounded lines and bytes, for example:

```sh
rg -n -F -M 200 -- 'symbol' path/to/owner | head -20
```

Open only the decisive lines. For cross-file relations, ask the existing Zoekt
index for a few path:line hits, then use SCIP or a language server for definitions
and references. Check revision, local edits, indexed coverage, and target
configuration. A text hit does not prove a call or domain relationship; verify
each decisive claim in current source and cite its path and line. Fall back to
scoped `rg` when an index is stale or misses a language. Use
`build-project-index` when building or refreshing an index is itself needed.

Build a deeper map only when the owner or contract remains unclear. Then read the
root overview, documentation index, and closest package README as needed; locate
the executable contract, producer, consumer, and focused tests. Inventory a
workspace only to find an unknown repository or cross-repository dependency. The
read-only `scripts/inventory_repos.py /path/to/workspace --max-depth 1` recognizes
Git directories and worktree files; skip caches, outputs, vendor trees, and
duplicate checkouts unless they matter to the question. Keep client operations
distinct from maintaining the client or server.

Load a task skill only when it adds a missing method: `plan-software-change` for
change sequencing, `estimate-resource-budget` for capacity, `systematic-debugging`
for an unexplained failure, or `verify-software-change` for regression evidence.

Treat registries, schemas, and contract tests as evidence of declared behavior;
inspect implementation and actual runs for behavior and result claims. A plan,
upstream feature, installed copy, or historical success cannot establish current
support. Verify a path, symbol, command, or target before citing it as existing.

When sources disagree, identify their versions and owners. Do not silently
merge a generated mirror, a dirty checkout, and a pinned release into one state.
For historical questions, find today's owner first, then inspect scoped history
and the relevant diff rather than relying on commit subjects.

Give the user the smallest useful map: owner, governing contract, way to exercise
it, and unresolved evidence gap. Do not create an architecture report or change
repository structure unless requested.
