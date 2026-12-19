---
name: cli-creator
description: Build a CLI for an API or script with stable JSON, resource discovery, pagination and installable entry points.
---

> **Cí dá ér yǐ yǐ** — 辞达而已矣

Make the command, output and exit status tell a caller what happened without reading the implementation.

# Build a composable CLI

Identify repeated jobs, authoritative API/SDK or existing script, intended command name and owning repository. Check whether the command already exists. Prefer the project's installed Python or Node tooling; introduce another runtime only for a concrete benefit and when it fits the task. A one-off transformation can remain a small script.

Expose discover/list/search, stable-ID lookup and exact-object operations for the needed workflow. Keep reads and effectful operations explicit, errors machine-readable under --json, pagination bounded and exit statuses meaningful. Provide help and a diagnostic command that distinguishes offline fixtures, missing configuration and endpoint failures. Do not require every possible command family for a small tool.

For indexed queries, include revision, scope and path:line or native object ID. Let callers limit results and request another page. Distinguish a complete empty result from an incomplete index or truncated page. Keep full source behind explicit retrieval.

Preserve existing auth/config conventions and target-host selection. Avoid embedding credential values in outputs or installed artifacts. For asynchronous jobs, carry returned IDs and distinguish submission, completion and requested outcome. Consult [agent CLI patterns](references/agent-cli-patterns.md) for composition and output design; apply only the relevant parts.

Package a normal console entry point/bin command using the owner's installation path. Test help, a relevant fixture or read and the installed command from outside the source tree. Add a companion task skill only when repeated use needs non-obvious guidance. User-authorized work proceeds under that scope; installing a CLI does not authorize unrelated service writes.

If the task also requires choosing an interface, consult the [shared interface guide](../mcp-builder/reference/interface-choice.md). Skip this decision when the interface is already fixed.
