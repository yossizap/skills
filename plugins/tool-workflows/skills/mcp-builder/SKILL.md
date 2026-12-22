---
name: mcp-builder
description: Choose between MCP, a CLI and a skill, or build, extend, test and optimize an MCP server for bounded context, reliable operations and offline use.
---

> **Liáng lì kě yǐ chōng chéng, ér bù kě yǐ zhì xué, yán shū qì yě** — 梁丽可以冲城，而不可以窒穴，言殊器也

Choose the interface that fits the caller. Compare a direct command with a reusable tool before adding a server.

# Build an MCP integration

## Choose the boundary

Identify the user's actual task, consumers, existing commands or APIs and ownership of side effects. For an interface decision, follow [MCP, CLI or skill](reference/interface-choice.md) and stop after the recommendation unless implementation is requested. Prefer a working command for local automation, a skill for reusable judgment, and MCP when clients need a shared tool contract. Combine them only for distinct responsibilities. For embedded interactive views use `create-mcp-app`. For distributing a finished tool offline use `package-offline-tool`. Use `cli-creator` for a CLI, `create-agent-skill` for authoring a procedure and `execute-stateful-tools` for operating an existing integration.

## Build for the deployed client

For shared code search, wrap the existing query engine. Preserve its revision, filters, result limits and evidence locations. Compare a representative call against the CLI including tool descriptions and returned bytes. Keep index creation separate from ordinary reads.

Reuse the project's SDK, language and version. Confirm the client's protocol revision, transport and supported capabilities. Use [design notes](reference/mcp_best_practices.md) for schemas, errors and pagination. Treat older SDK snippets as examples. The selected protocol and installed package decide compatibility.

Use [Python notes](reference/python_mcp_server.md), [TypeScript v1 notes](reference/node_mcp_server.md) or [TypeScript v2 notes](reference/node_mcp_server_v2.md) only for the selected SDK. They are versioned source examples, not a requirement to adopt a different package. The [official Python SDK guide](https://raw.githubusercontent.com/modelcontextprotocol/python-sdk/main/README.md) describes the upstream interface. Check the selected installed package when examples differ.

Choose stable IDs and focused actions. Return a bounded answer with enough evidence to continue. Distinguish missing data, invalid requests and failed operations. For a large catalog or verbose calls, [reduce both discovery and result costs](reference/interface-choice.md#control-the-context-cost). Preserve a path to the original evidence.

For long jobs, remote clients, shared hardware or offline distribution, use [operations and deployment](reference/operations.md). Document how to launch, connect, recover and verify effects. A transport acknowledgement alone cannot establish completion.

## Verify

Run discovery, a real bounded call, an invalid input and a meaningful failure case. The [evaluation guide](reference/evaluation.md) covers the [stdio probe](scripts/probe_stdio.py), [echo fixture](examples/echo_server.py), conformance checks and matched comparisons. Report separately what the protocol, host and domain checks established. Adding a server does not connect an external account or authorize unrelated actions.

For wire compatibility or host acceptance, use the [protocol and test recipes](reference/protocol.md).

## Cross-interface contracts

For products with several public interfaces, map each workflow to supported SDK calls, CLI commands and tool schemas. Mark intentional gaps. Drive a common input and an invalid one through installed adapters and compare effective scope, domain result and persisted artifacts. A matching tool list proves discovery only.

Run `python3 examples/recovery.py` from this skill with MCP Python SDK 1.23.3 and assertions enabled. The [stdio drill](examples/recovery.py) kills a disposable child after committing A, restarts against temporary SQLite state, rejects stale B and exercises duplicate suppression. The database row is the entire effect. It does not make an external device action atomic.
