---
name: build-project-index
description: Build or refresh a local source and symbol index for repeated cross-file navigation in a large repository, then verify query freshness and relationship evidence.
---

> **Gōng yù shàn qí shì, bì xiān lì qí qì** — 工欲善其事，必先利其器

Inspect maintained tools and working implementations before replacing them.

# Build a project index

Use this workflow when repeated searches, cross-file references, or multiple languages make one-off `rg` searches costly. For a small known owner, use `rg` and the owning build instead. `navigate-project` finds the owner and instructions; this skill builds and checks reusable local search and code-intelligence evidence. An index does not replace current source, tests, or a domain-specific acceptance check.

## Fix scope and revision

Name the Git root, target commit or worktree, branch, languages, generated-source status, and question before indexing. Read applicable repository guidance. Keep indexes outside source, under an ignored local cache; do not vendor or publish them by default. Record indexer versions, build configuration, repository commit, dirty status, indexed paths, and command. A Git-only Zoekt index may omit uncommitted edits. If source, build flags, dependencies, or generated files change, treat affected symbol evidence as stale. Refresh the affected index and check it against the current revision before citing it. An incremental flag saves work; it does not prove the result is fresh. Validate refresh with a changed-file hit and a deleted-file miss, then inspect the source at each returned path.

## Choose the smallest useful index

| Question | First choice | Check before relying on it |
| --- | --- | --- |
| Where is this string or path across repositories? | Existing Zoekt index, or scoped `rg` for local edits | Revision, file filters, ignored and generated inputs |
| Which symbol does this reference resolve to? | Configured language server or matching SCIP index | Compile flags, target and environment |
| What might call this function without a configured build? | [CodeGraph](references/codegraph.md) for a supported language, or Ctags for definitions | Read the caller and check ambiguous names or indirect dispatch |
| What actually ran, built or connected? | Repository query, build metadata, simulator or test | Match the configuration and observe the deciding event |

Use one path until a specific question remains unanswered. Skip index construction when a direct lookup settles the issue. For repeated work, keep the source revision, refresh command and one known query with the repository's existing build instructions. Store generated data outside tracked files.

## Build the selected index

Use Zoekt for bounded literal/path discovery across the selected Git repositories. Use its local index/refresh command only after checking the installed binary and flags. Limit results by repository, path, language, and count; record truncation. Read the matched source rather than inferring behavior from a hit. For a concrete symbol relation, generate SCIP with the language's maintained indexer: `scip-clang` for C/C++/CUDA with a matching compilation database and generated headers available, `scip-python` in the intended Python environment, or `scip-typescript` against the intended package and `tsconfig`. Check indexer diagnostics and document coverage. See [language setup and query limits](references/indexers-and-evidence.md).

In this collection's checkout, the optional `scripts/code-search.py` wrapper gives a checked local Zoekt path: `index NAME REPO`, `status NAME`, then `query NAME PATTERN --limit 20`. It requires a clean Git tree and checks HEAD and shard metadata before each query. When this skill is installed alone, use the installed Zoekt commands directly and record the same revision, coverage, and refresh evidence; the root wrapper is not part of the skill package.

For a local SCIP file, use the included bounded query helper after checking the installed `scip` CLI. From this skill directory, first list candidate symbol IDs, then use the exact ID for definitions, references, and declared SCIP relationships:

```sh
python3 scripts/query_scip.py /path/to/index.scip --contains 'process' --limit 20
python3 scripts/query_scip.py /path/to/index.scip --symbol 'exact SCIP symbol ID' --limit 20
```

The helper reports truncation. For a very large SCIP file, use a maintained code-intelligence service rather than loading the whole index just for one query. The helper and reference files travel with this skill when it is installed alone.
SCIP `local` IDs are only unique within one document. Pass `--path` with an exact document path for them; the helper refuses an unscoped local-symbol query.

Use SCIP definitions/references to nominate a call, implementation, type, or import edge. Confirm the edge in current source and its build/configuration path. SCIP occurrences express symbol relations; they do not establish runtime control flow, physical connectivity, deployment, or installed population. For a domain graph, state the exact relation and where it ends. For example, component pin adjacency can identify a candidate connection, but does not establish a routed conductor or populated part. Check the routing and assembly evidence separately. Test the same relation rule across all relevant IDs, not a hand-picked example; retain exceptions as observations.

## Answer with bounded evidence

Give the query and index revision, the smallest file:line path from entry point to owner, the verified relationship, and the missing edge or coverage limit. If an index is stale or a language is unindexed, say so and fall back to a scoped source search. Stop when current source and a discriminating consumer or domain check support the requested answer.

## Guide retrieval freshness

Test a guide rename, deletion and body replacement. Query old and new terms and compare against working-tree text and scoped authority. SQLite FTS5 external-content queries can return a current body for obsolete indexed tokens. Synchronize writes, rebuild after initial population and test both hits and misses before trusting ranking.

Run `python3 scripts/guide_trial.py` with SQLite FTS5. The [controlled trial](scripts/guide_trial.py) compares direct token scanning with ranked retrieval before and after edits, deletion and rebuild. An archived guide repeats the query term. Check the current owner separately from rank. The join hides deleted rows, not stale matches on surviving IDs. This small fixture cannot establish speed or usefulness on unseen repositories.
