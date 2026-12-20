# Local CodeGraph

Use [CodeGraph](https://github.com/colbymchenry/codegraph) for a local symbol or caller search when there is no maintained semantic index. Prefer an existing project query for domain relationships. Treat inferred callers as candidates, especially across generated code, macros and dynamic dispatch.

## Stage once

The Linux x64 npm distribution includes a platform-specific runtime. On a connected staging host with the target OS and architecture, choose an empty directory outside the source tree. Check the target package and license before redistribution.

```sh
export CODEGRAPH_TELEMETRY=0
npm install --prefix "$bundle" --no-audit --no-fund @colbymchenry/codegraph@1.6.7
"$bundle/node_modules/.bin/codegraph" --version
```

Transfer the staged directory with symlinks and executable bits intact. For this Linux x64 version the bundled executable below runs without a system Node installation. Verify the version offline. Keep [anonymous usage reporting](https://github.com/colbymchenry/codegraph/blob/main/TELEMETRY.md) disabled in the invoking environment. Skip host registration for CLI use.

## Query a disposable checkout

```sh
export CODEGRAPH_TELEMETRY=0
cg="$bundle/node_modules/@colbymchenry/codegraph-linux-x64/bin/codegraph"
"$cg" --version
"$cg" init --local-only -y
"$cg" status
"$cg" query "$symbol" --limit 5
"$cg" callers "$symbol"
```

Read the edge label and the source line. In a two-file Python or TypeScript project, `callers count_frames` can return both the file that imports the symbol and the function that calls it. Count the call at `return count_frames()` separately from the import. Even a resolved source call can be unreachable in the selected build.

Use an absolute bundle path. Initialization creates a local `.codegraph/` directory. Confirm the indexed file count and compare a caller with current source at the reported line. For an incremental check, rename a known function and its callers in the disposable copy. Run `"$cg" sync`, check the new callers and verify that the old definition disappeared. A missing hit can also mean an unsupported language or an excluded path. For compiler-resolved references, use a matching SCIP index or language server.
