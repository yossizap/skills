# Operating an MCP integration

Use this reference when a server starts work that outlives one call, controls shared resources, or must run on several hosts. Check the protocol actually used by the client and server. Keep application job state independent of the transport.

| Revision | Connection and recovery |
|---|---|
| [2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle) | Initialize and negotiate capabilities before normal calls. HTTP sessions and resumption depend on support. |
| [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle) | Requests carry version and capabilities in metadata. Servers must implement `server/discover`. Clients may skip discovery. There is no protocol session or initialization handshake. The [revision changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog) remove SSE redelivery and move Tasks to a separate extension. |

Use the SDK's matching lifecycle. On a broken response stream, reconcile the effect before retrying. Do not assume one revision’s task methods or notification support work on another.

## Long jobs and cancellation

Give a started operation a stable ID, an owner, a status read, and a result read. State whether the returned tool result means accepted, running, or completed. Persist enough state to recover after a server restart when the promised lifetime crosses a connection. Bound concurrent jobs, queue depth, runtime, retained results, and polling rate. A progress notification is useful for an active request, but is optional and cannot by itself prove completion. Keep progress tokens tied to the active request and stop notifications at terminal state, as specified in [progress](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/progress).

The 2025-11-25 [Tasks feature](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks) provides durable task IDs, status, result retrieval, and task cancellation, but is experimental and must be negotiated. Use it only when both client and server support the needed capability. Otherwise expose explicit job tools with equivalent domain behavior. On that revision, for an ordinary in-flight request, [cancellation](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/cancellation) is a notification and may race completion or be ignored. A task-augmented request uses `tasks/cancel`. Define whether cancelling work also rolls back an external effect. Never imply rollback from a cancelled transport call.

## Retries, reconnects, and ownership

A lost response leaves the effect unknown. Accept a client-supplied idempotency key for mutations that may be retried, bind it to the authenticated owner and canonical request, and return the prior job/result for an exact retry. Reject a changed request under the same key. On reconnect, authenticate again, restore any required client state, and read the job before resubmitting. Keep job identity separate from a connection or JSON-RPC request ID. Streamable HTTP disconnection does not cancel a request, and stream resumption is optional under the [2025-11-25 transport specification](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports). Test response loss before and after the external effect, plus restart and exact/changed retries.

Authorize status reads, result reads, cancellation, and continuation separately for the owner or an explicitly delegated actor. For hardware, identify the physical instrument by a stable resource key, acquire a lease before any state-changing setup, and hold it through cleanup. Bound lease lifetime, record the holder and job, and release only the lease acquired by that attempt. Check contention across two clients, failure during acquisition, cancellation, restart, and teardown. A successful tool call does not prove hardware accepted a command or reached the requested state.

## Offline package and host smoke checks

Bundle the server code, pinned dependencies or local artifacts, launch command, required environment, and a small safe fixture. Keep credentials outside the package. For stdio, reserve stdout for MCP messages and use stderr for logs. For Streamable HTTP, document endpoint, authentication, and origin policy. Both transport rules are in the [MCP transport specification](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports). For a desktop host that accepts MCP bundles, consider MCPB and verify the packaged runtime for each OS and architecture. Otherwise stage a pinned wheelhouse or dependency cache and a launcher with explicit paths. Test from outside the source tree with network downloads disabled. Exercise an offline install in a fresh environment and record the exact package versions and runtime used.

Use each host's current documented connection mechanism rather than assuming a shared config file or command syntax. Run the same bounded smoke sequence through the host's effective tool registry:

| Host | Verify in that host |
|---|---|
| Codex | Server visible, tool schema listed, safe call, invalid input, cancellation or job readback if supported |
| OpenCode | Same checks with its effective MCP registry and process/endpoint settings |
| Oh My Pi | Same checks with its effective MCP registry and process/endpoint settings |
| Claude Code | Same checks with its effective MCP registry and process/endpoint settings |

For each host, record transport, observed protocol and capabilities, launch or connection error, actual tool result, and whether the optional long-job path was exercised. A direct SDK test establishes server behavior, not host integration. Report hosts not available as untested rather than inferring support from identical configuration files.

## Compare hosts on one fixture

Use the same server build and immutable fixture in each requested host. Record the host version, launch command or endpoint, SDK, transport and observed revision. Start a fresh client, verify discovery, retrieve a known record by ID, request a missing record and repeat the valid call after restart. For paged tools, include a second page with a known boundary record. Compare IDs, units and error categories against the fixture or an independent CLI result. Ignore display formatting.

Record one row per host with the observed values, first failing step and evidence path. Separate a missing runtime, failed launch, unsupported feature and incorrect result. For Apps, score the plain result and the embedded view independently. For context comparisons, keep model and prompt fixed and measure discovery, calls and result tokens separately where available. Mark unreported counts unknown.
