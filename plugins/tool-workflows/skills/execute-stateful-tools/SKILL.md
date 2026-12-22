---
name: execute-stateful-tools
description: Carry out multi-step MCP or structured API workflows with capabilities, explicit resource identities, plans, asynchronous runs, validation, and recovery. Use when tool success, execution completion, and requested outcomes can differ.
---

> **Shèn zhōng rú shǐ, zé wú bài shì** — 慎终如始，则无败事

Check the final state on failure as well as success.

# Execute a stateful tool workflow

Discover the available service tools and their actual request/response contracts.
Use service-provided capability and documentation discovery when available.
Read only the relevant version-matched guide; an implementation feature does
not imply that every CLI, MCP, or API projection exposes it.

Preserve explicit user constraints when translating to typed inputs: identities,
counts, interval, source, formats, and requested validation scope. Compare the
effective request against those constraints before execution. A preview can make
this reviewable without creating an extra approval gate for already authorized
work. Missing inputs must not silently become synthetic or example data.

Carry returned resource IDs, run IDs, versions, and output paths forward. Avoid
implicit current-resource assumptions. Use expected versions and idempotency
keys only when the service supports their semantics. Independent reads may be
batched; state-dependent mutations follow their actual dependencies.
For process-scoped IDs, retain the server instance/session generation too; the
same numeric ID after a restart may identify different work.

Inspect structured plan readiness before execution and structured results after
it. Keep transport success, request fulfillment, generation, validation, and
domain acceptance separate. An empty error list, file presence, or a completed
HTTP request does not establish the requested outcome.

For incomplete or failed work, read [recovery.md](references/recovery.md) before
repeating a mutation. Inspect the existing run and invoke the missing check when
supported. Keep failed artifacts and findings; do not change the requested
inputs or regenerate automatically to erase a failure.

Use compact summaries and bounded detail pages. Report requested versus actual
values, whether the requirement was met, and the supporting evidence when a
shortfall or partial result matters. For example, 10 completed of 12 requested
leaves 2 unmet even if `allow_partial` permitted execution. Service receipts can
verify consistency; they do not certify interpretation or human approval.

If the task also requires choosing an interface, consult the [shared interface guide](../mcp-builder/reference/interface-choice.md). Skip this decision when the interface is already fixed.

## Partial completion drill

Drop the reply after group A commits and before B starts. Reconnect and query the durable operation ID. Compare current and reopened group states. Never replay A merely because the transport failed. Resume B only with verified scope, current revision and supported resume semantics. A historical report may be read-only. If state cannot be reconciled, report unknown and stop mutations.
