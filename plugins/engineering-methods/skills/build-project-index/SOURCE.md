# Sources and adaptation

This is an original offline workflow. It combines Zoekt's maintained local Git indexing and bounded search with SCIP's symbol and occurrence model. The coverage and freshness gates are local engineering requirements, not guarantees from either upstream tool.

- [Zoekt command usage](https://github.com/sourcegraph/zoekt/blob/main/README.md) documents local Git indexing, searching, and local synchronization.
- [Zoekt Git indexer flags](https://github.com/sourcegraph/zoekt/blob/main/cmd/zoekt-git-index/main.go) document the incremental option.
- [SCIP protocol](https://github.com/scip-code/scip/blob/main/scip.proto) defines documents, occurrences, symbols, and relationships.
- [SCIP CLI reference](https://github.com/scip-code/scip/blob/main/docs/CLI.md) documents `scip print --json` for stable machine-readable inspection.
- [scip-clang](https://github.com/sourcegraph/scip-clang/blob/main/README.md) documents C/C++/CUDA coverage and compilation database requirements.
- [scip-python](https://github.com/sourcegraph/scip-python/blob/main/README.md) documents its Python environment requirements.
- [scip-typescript](https://github.com/sourcegraph/scip-typescript/blob/main/README.md) documents TypeScript and JavaScript indexing against project configuration.
- [CodeGraph](https://github.com/colbymchenry/codegraph) documents an optional local, single-repository graph and `codegraph init` workflow. Its freshness claims still require local verification.
