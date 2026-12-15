# MCP wire checks

Match the protocol revision to the installed client and server. Resolve the matching schema in the mirrored [protocol repository](https://github.com/modelcontextprotocol/modelcontextprotocol) before copying field names. Record the exact revision and SDK. A package version alone cannot identify the protocol in use.

| Check | [2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle) | [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
|---|---|---|
| First exchange | Client sends `initialize`, checks the version and capabilities, then sends `notifications/initialized`. | Requests carry protocol version and client capabilities in `_meta`. Servers implement `server/discover` for clients that request discovery. |
| HTTP recovery | Honor any issued session ID and check transport support for resumption. | No MCP session ID or SSE replay. Reconcile outstanding operations by application ID. |
| Long-running work | Check experimental task capabilities before use. | Check the separate Tasks extension or use explicit job tools. |

For tools, inspect `tools/list` and follow opaque `nextCursor` values as `cursor` until absent. That cursor pages the catalog. A particular search tool can have its own independent pagination contract. Validate each call against its advertised input schema and successful structured content against the declared output schema. Check both JSON-RPC errors and tool results carrying `isError`. A transport success alone cannot establish application success.

## Local checks

Use pinned, preinstalled [Inspector](https://github.com/modelcontextprotocol/inspector) and [conformance](https://github.com/modelcontextprotocol/conformance) executables. Set the two variables to their local executable paths. Check supported revisions and flags first. Run from the skill directory with the matching Python SDK installed.

```sh
python scripts/probe_stdio.py --server examples/echo_server.py --exercise-echo
"$INSPECTOR" --cli --help
"$CONFORMANCE" server --help
```

In Inspector select stdio, command `python`, argument `examples/echo_server.py`. List tools and call `echo` with `{"value":"fixture-17"}`. Check the exact returned text. Omit the required field and verify a failure, then repeat the valid call. Preserve the transcript.

For an independent HTTP test server already listening at the example address, a suite supporting the handshake revision can run this focused scenario.

```sh
"$CONFORMANCE" server --url http://localhost:3000/mcp --scenario server-initialize
```

The bundled echo server speaks stdio. It does not provide that HTTP endpoint. For a handshake-free revision select a matching discovery scenario from the installed suite or record the coverage gap. Report the scenario, revision and result separately from [host behavior](operations.md#compare-hosts-on-one-fixture).
