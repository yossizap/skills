# Indexer selection and evidence limits

| Source | Prerequisite | Useful evidence | Missing edge to verify |
| --- | --- | --- | --- |
| Zoekt | Local indexed Git revision | File, path, text hit | Symbol identity, current dirty edits, behavior |
| C/C++/CUDA SCIP | Matching `compile_commands.json`, generated headers, target flags | Definitions and references selected by the compiler context | Unindexed translation units, runtime dispatch, binary selected at deployment |
| Python SCIP | Intended interpreter environment and package versions | Imports, definitions, references covered by the indexer | Dynamic imports, runtime monkey patching, active environment |
| TypeScript SCIP | Installed dependencies and intended `tsconfig` or workspace | Imports, definitions, references in configured project | Different build target, generated JS, runtime binding |

For a single repository with no need to maintain separate Zoekt and SCIP artifacts, [CodeGraph](codegraph.md) is an optional local graph alternative (disable telemetry before initialization). Check its installed version, supported language and framework coverage, and reported index state before using its results. Its automatic sync claim still needs a changed-file and deleted-file probe for the current task. Do not install its agent integration just to answer a repository question.

For CMake projects, obtain the compilation database from the build configured for the actual target (commonly `-DCMAKE_EXPORT_COMPILE_COMMANDS=ON`). Run `scip-clang` from the project root and first index a small compilation-database slice with diagnostics if the full build is expensive. CUDA compile options and generated headers must match the target. Python and TypeScript indexing should use the environment and dependency lock selected for the task, not a convenient global installation. Save every index beside a manifest of the source revision, indexer version, command, configuration, and covered paths.

The query sequence is narrow: find candidate files by path/content; identify the precise symbol in current source; inspect SCIP definition and references; trace the consumer or build edge; run a discriminating check. Distinguish `defined in`, `references`, `calls`, `depends on`, `connected to`, and `deployed as` rather than collapsing them into one graph edge. An absent result is meaningful only after checking that the relevant file, language, and build configuration were indexed and the query was not truncated.

For incremental refresh, compare the index manifest with the current Git commit and tracked dirty state before querying. Reindex when they differ. Confirm an edited symbol appears at its new location and a deleted symbol disappears; if not, rebuild the affected index from scratch. A clean Git revision does not prove generated files or dependency versions match, so check those inputs separately. Do not cite stale results as current behavior.
