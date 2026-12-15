---
name: navigate-project
description: Find where a feature lives, which instructions apply and how to build and test it in an unfamiliar repository or workspace.
---

> **Wù yǒu běn mò, shì yǒu zhōng shǐ** — 物有本末，事有终始

Start at a working entry point and follow the path to the code that owns the behavior.

# Navigate a project

If you know which package implements the feature, start there. Inventory the
workspace only when you need to locate the package or trace a dependency across repositories.

For a directory collection, discover Git roots at shallow depth and stop at each
repository. Recognize both `.git` directories and worktree `.git` files. Skip
caches, run outputs, vendor trees, and duplicate checkouts unless they are the
subject of the request. The read-only helper lists roots and entry points without
reading source or configuration values:

```sh
python scripts/inventory_repos.py /path/to/workspace --max-depth 1
```

Read applicable `AGENTS.md`, the root overview, the documentation index, and the
closest package README. Activate a local skill by the task, when it adds a method
the owner does not already provide. For a change plan use `plan-software-change`;
for capacity sizing use `estimate-resource-budget`; for an unexplained failure
use `systematic-debugging`; for final regression evidence use
`verify-software-change`. These are optional routes, not a bundle to load for
every navigation task. Keep client operations distinct from maintaining the
client or server.

Locate the executable contract, producer, consumer, focused tests, and current
documentation for one topic. Search paths first with `rg --files` or
`git ls-files`, then use `rg -n` within those owners. Use a maintained symbol
index when available for exact definitions. Broaden only to resolve a named gap.

Treat registries, schemas, and contract tests as evidence of declared behavior;
inspect implementation and actual runs for behavior and result claims. A plan,
upstream feature, installed copy, or historical success cannot establish current
support. Verify a path, symbol, command, or target before citing it as existing.

When sources disagree, identify their versions and owners. Do not silently
merge a generated mirror, a dirty checkout, and a pinned release into one state.
For historical questions, find today's owner first, then inspect scoped history
and the relevant diff rather than relying on commit subjects.

Give the user the smallest useful map: where the task belongs, the governing
contract, the way to exercise it, and any unresolved evidence gap. Do not create
an architecture report or change repository structure unless requested.
