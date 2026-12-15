# Choose the interface by the job

Start with two real requests and the host that must fulfill them. Identify where data lives, who owns state, whether a shell is available, the cost of a mistaken retry and the smallest result needed for the next decision. Inspect existing commands, client libraries and MCP tools before adding a surface.

| Need | First choice | Example |
|---|---|---|
| One reproducible local operation | Existing command or script | Run a named CTest suite and keep its log on disk. |
| A procedure the agent repeatedly misses | Skill over existing commands or tools | Explain which checks distinguish host simulation from device qualification. |
| Stable automation for humans, CI and shell agents | CLI with predictable exit codes and bounded machine output | Query CI with `glab`, filter locally and return failing job IDs. Use `cli-creator` for a missing command. |
| Shared live data or controlled operations across clients, including hosts without shell access | MCP backed by the owning service | Let several clients inspect a queue, submit a job and read the result by ID. |
| Both domain enforcement and judgment | Thin MCP adapter plus a task skill | A scheduler arbitrates instrument leases. A skill explains when to reserve, measure and release. |

A CLI can use a remote service. An MCP server can run locally. State alone does not require MCP. If a shell agent already has a reliable CLI, document the missing step before wrapping every flag. If several clients need the same operation, share a library or service for validation, authorization, retries and state. Keep workflow advice out of always-loaded schemas. Put authoritative checks in the implementation where every caller encounters them.

## Design for the next decision

- Give frequent actions distinct, discoverable names. Explain when to choose each, what it changes, what identity it needs and how to continue. Test a nearby request that should select a different tool.
- For a broad catalog, first try a task-specific subset or host-native tool search. OpenAI Responses supports `allowed_tools` for remote MCP. Verify the actual host's support and visible inventory. Filtering discovery does not grant or revoke access.
- If native search is unavailable, a bounded operation search can return IDs and matching input schemas on demand. Validate a selected operation against its exact schema and permissions. Keep high-impact actions explicit. Avoid a generic command executor or untyped catch-all.
- Use tools for callable operations. Offer addressable documents as resources and user-selected workflows as prompts where clients support them. Keep a bounded read path for clients lacking those features. Add interactive widgets or desktop bundles only for a supported consumer that needs them.

## Control the context cost

Optimize both the definitions a client shows and the results it returns. A tiny response that forces ten follow-ups can cost more than a complete summary. Project fields and filter, aggregate or join near the data source. With a shell, keep intermediate rows in a script and pass the model the computation's answer. With a server, implement the same bounded operation over the service.

For “Which builds failed?”, return a compact domain payload such as

```json
{"failures":[{"job_id":"j17","stage":"test","reason":"timeout"}],"next_cursor":"p2"}
```

The cursor means more results exist. For exhaustive counts run an aggregate across the requested scope or consume all pages. For diagnosis fetch only the relevant excerpt by job ID and line range. Keep the full log in a permitted artifact store. Verify that the consumer can actually read its handle. Preserve units, revisions, warnings, omitted ranges and terminal status. Make truncation explicit. Use stable ordering and a snapshot identity when pages can drift.

Bound item count and serialized size, including a single oversized item. Prefer a compact default with optional fields or detail. Preserve structured fields and any compatibility text expected by the client. Inspect what the model actually receives before claiming savings. Compare task outcomes and total usage with the [evaluation procedure](evaluation.md).
