# Optional local code search tools

These open-source CLIs are staged only for local, offline source navigation. No Sourcegraph server, account, upload, or enterprise component is required. The checked-in setup uses a private `.local/code-search-tools` directory. Set `CODE_SEARCH_STORE` to another private directory before `install` when the repository filesystem lacks space; the setup script links it from `.local`. The scripts do not modify system packages or the user's global npm/Go installation. [CodeGraph](../plugins/engineering-methods/skills/build-project-index/references/codegraph.md) is a separate optional graph workflow.

## Install commands for the current user

From the retained skills checkout run `sh install.sh --checkout "$PWD" --code-search install`. It uses the staging script below, installs CodeGraph 1.6.7 in an isolated conda-forge prefix when Conda is available and falls back to its checksum-verified [Linux x64 release](https://github.com/colbymchenry/codegraph/releases/tag/v1.6.7). Set `CONDA_EXE` and `CODEGRAPH_CHANNEL` for internal mirrors. The CodeGraph launcher disables telemetry. The Python and TypeScript SCIP indexers use their locked npm packages. The packages called `scip` on PyPI and conda-forge serve other purposes.

Put `~/.local/bin` on PATH. Installation preserves existing commands there. The native `scip-clang` link is created only when the binary runs on the host. See the container instructions below for older hosts. For disconnected installation, retain the checkout, its private store and Node runtime, then run `sh install.sh --checkout "$PWD" --code-search offline`. Keep Conda prefixes at their original absolute paths. Stage search tools separately from repository indexes.

## Where each tool belongs

Start with the [decision table](../plugins/engineering-methods/skills/build-project-index/SKILL.md#choose-the-smallest-useful-index). The agent can use whichever tool already covers the question. No server registration, universal indexing step or background watcher is required.

| Location | Contents |
| --- | --- |
| Repository README or developer guide | Existing build target, native query, useful checks and any exceptional setup |
| `.local/code-search-tools/bin` and `node/node_modules/.bin` | Shared staged CLI tools |
| `.local/code-search-tools/indexes/zoekt/<name>` | Generated text shards and freshness metadata managed by the wrapper |
| `.local/code-search-tools/indexes/<project>/<target>/` | Suggested private directory for compilation database, SCIP output and revision notes |
| Disposable checkout | Optional CodeGraph database, separate from the maintained source |

Keep machine-specific paths out of agent instructions. When a project already exposes a reliable command, document its arguments and expected output once. Use the same command for the next check. For example, a simulator can separate a FIFO read at the clock edge from a flag observed after the edge. A text search alone cannot establish that timing.

## Components and sources

| Component | Pinned source | License | Purpose |
| --- | --- | --- | --- |
| [Zoekt](https://github.com/sourcegraph/zoekt) | Git commit `273b279f1963225e474de2225f1867f2d3d45393` | [Apache-2.0](https://github.com/sourcegraph/zoekt/blob/main/LICENSE) | Local Git trigram index and query CLIs |
| [Go](https://go.dev/dl/) | `go1.27.5` Linux amd64 archive, SHA-256 pinned in script | [BSD-3-Clause](https://go.dev/LICENSE) | Build Zoekt locally |
| [SCIP CLI](https://github.com/scip-code/scip) | `v0.10.0` Linux amd64 release, SHA-256 pinned in script | [Apache-2.0](https://github.com/scip-code/scip/blob/main/LICENSE) | Inspect `.scip` artifacts, print JSON, lint, stats |
| [scip-python](https://github.com/sourcegraph/scip-python) | npm `@sourcegraph/scip-python@0.6.8` | MIT (bundled Pyright license) | Python semantic indexer |
| [scip-typescript](https://github.com/sourcegraph/scip-typescript) | npm `@sourcegraph/scip-typescript@0.5.2` | [Apache-2.0](https://github.com/sourcegraph/scip-typescript/blob/main/LICENSE) | TypeScript/JavaScript semantic indexer; requires Node 22.13+ |
| [scip-clang](https://github.com/sourcegraph/scip-clang) | `v0.4.3` Linux x86_64 release, SHA-256 pinned in script | [Apache-2.0](https://github.com/sourcegraph/scip-clang/blob/main/LICENSE) | C/C++ indexer; needs `compile_commands.json` |

The npm dependencies are fixed by [the local package lock](../scripts/code-search-node/package-lock.json). The setup script verifies downloaded Go, SCIP CLI, and scip-clang files against pinned hashes. License texts remain in the private store under `licenses/`; npm's own transitive licenses remain inside `node_modules`.

## Stage and reuse

On Linux x86_64 with `git`, `curl`, `tar`, Python 3.8+, Node 22.13+, and npm available:

```sh
# Optional when .local has too little space:
CODE_SEARCH_STORE=/path/on/large/volume bash scripts/stage-code-search.sh install
bash scripts/stage-code-search.sh check
bash scripts/stage-code-search.sh offline
```

`install` downloads pinned inputs, builds two Zoekt CLIs, and installs the locked npm indexers into the private store. `check` and `offline` use existing staged files only. For an offline replay, retain the private store, disconnect networking, and run `offline`; that checks executable entry points without fetching dependencies. Rebuilding from source offline additionally needs the staged Go archive, source checkout, npm cache, and all fetched Go modules. The documented proof here applies to the current Linux x86_64 host, not ARM or an arbitrary container ABI.

## Zoekt: index, freshness, bounded query

```sh
python scripts/code-search.py index project /path/to/clean-git-repo
python scripts/code-search.py status project
python scripts/code-search.py query project 'target_symbol' --limit 20
```

The wrapper uses `zoekt-git-index -incremental` with a separate shard directory per name under `.local/code-search-tools/indexes/zoekt/`. It requires a clean Git worktree and records the exact commit, indexer hash, shard sizes, modification times, and shard hashes in `.source.json`. `status` rehashes shards; `query` checks the source revision and dirty state plus shard size and modification time before searching. A same-size shard change that preserves its modification time requires `status` to detect. A refresh is another `index` call. `query` caps displayed lines and characters. It searches committed source content only. The wrapper is optional: the staged upstream CLIs are also directly available at `.local/code-search-tools/bin/zoekt-git-index` and `.local/code-search-tools/bin/zoekt`.

The local smoke check indexed a clean Git checkout with 5,766 files into one 159,784,347-byte shard. `status` confirmed the recorded commit and shard checksum; a bounded query returned two file-and-line results. The source paths and index contents remain private under `.local`.

## SCIP: semantic indexes and inspection

`scip-python` and `scip-typescript` are in `.local/code-search-tools/node/node_modules/.bin/`. They generate binary `index.scip` files; `scip print --json FILE` provides scriptable JSON and `scip stats --from FILE` provides summary counts. Indexes are snapshots of a project and should be regenerated after source or dependency changes. They do not replace a compiler or test run.

```sh
.local/code-search-tools/node/node_modules/.bin/scip-python index --cwd /path/to/python-project --target-only /path/to/package --output /path/to/index.scip
.local/code-search-tools/node/node_modules/.bin/scip-typescript index --cwd /path/to/ts-project --output /path/to/index.scip --no-progress-bar --no-global-caches
.local/code-search-tools/bin/scip print --json /path/to/index.scip
.local/code-search-tools/bin/scip stats --from /path/to/index.scip
```

`scip-clang` requires a compilation database for real C/C++ index quality. Its v0.4.3 Linux binary also requires GLIBC 2.38 or newer. If the host libc is older, use an already available offline container image with GLIBC 2.38+ and a C++ compiler matching the compilation database. The setup script verifies the binary's hash and reports the host limitation without installing a new libc. The supplied [Dockerfile](../scripts/scip-clang.Dockerfile) stages Clang, GCC, CMake and Ninja for native Linux x86_64. Build once on a connected machine with the optional CLIs already staged. The base image digest is pinned. Debian packages follow the configured repositories, so transfer the built image for identical offline reuse.

```sh
docker build -t skills-scip:0.4.3 - < scripts/scip-clang.Dockerfile
bash scripts/check-scip-container.sh
```

The [offline check](../scripts/check-scip-container.sh) mounts the CLI directory and fixture read-only, builds and executes a C++ program with a standard header, and requires both its definition and cross-file reference in the index. For a trusted CMake project use the same container for configuration and indexing so that compiler and include paths agree. Replace the source path, output directory and build flags for your target.

```sh
store=$(realpath .local/code-search-tools)
project=$(realpath /path/to/project)
out="$store/indexes/example/native"
mkdir -p "$out"
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges \
  --user "$(id -u):$(id -g)" -e HOME=/tmp \
  -v "$store/bin:/tools:ro" -v "$project:/src:ro" -v "$out:/out" \
  skills-scip:0.4.3 sh -ec '
    cmake -S /src -B /out/build -G Ninja -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
    cmake --build /out/build
    scip-clang --compdb-path /out/build/compile_commands.json --index-output-path /out/index.scip --jobs 1
  '
```

The example assumes all dependencies are local. Cross builds require their own toolchain, generated headers and sysroot. A host index cannot establish which code a Yocto image included.

The container check passed with Clang 19.1.7 and scip-clang 0.4.3, with zero errored translation units. Separate two-file probes found cross-file references with scip-python and scip-typescript. CodeGraph 1.6.7 found the function caller in Python, TypeScript and C++, and also returned an import edge in the first two. Those probes check tool operation only. For an unversioned Python fixture, supply valid package metadata or an indexed Git revision. Here an unborn Git HEAD and absent package metadata caused scip-python to fail during symbol construction.

Earlier local smoke checks produced a six-document Python index (4,676 occurrences), a six-document TypeScript index (449 occurrences), and a three-document C++ index from two translation units. All could be inspected with `scip print --json`. The Python run reported a package-discovery fallback but emitted its index. `scip lint` reported local-symbol consistency diagnostics on the generated indexes, so they are inspectable rather than lint-clean artifacts. These are host smoke checks, not a clean-room offline install proof. No generated indexes, dependency caches, or downloaded binaries are tracked.

The staged SCIP CLI and the Python and TypeScript indexer entry points each returned their pinned version inside an existing `--network none` container with the staged tree mounted read-only and a compatible Node executable supplied. This verifies offline reuse of those entry points on that container runtime; it does not verify rebuilding or indexing every project in that container.
