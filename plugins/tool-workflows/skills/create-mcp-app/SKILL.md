---
name: create-mcp-app
description: Build or add an interactive MCP App view linked to a tool, with an ordinary MCP result for clients that cannot render the view.
---

> **Yǒu zhī yǐ wéi lì, wú zhī yǐ wéi yòng** — 有之以为利，无之以为用

Keep the tool useful without its view. Add a visual interaction only where it helps the user decide or act.

# Create an MCP App

Use this for an MCP tool that needs a picker, form, visual preview, dashboard, or other in-chat interaction. If the task only needs plain text or a simple confirmation supported by the host, use the ordinary MCP tool or elicitation surface. For an existing server, follow its language, transport, authentication, and SDK major version. For a new server, establish those contracts before choosing a UI framework. The [MCP server skill](../mcp-builder/SKILL.md) covers the base tool contract.

## Build the smallest vertical slice

1. Name the user's action and the result the model or terminal client needs. Define one focused tool with validated input, stable IDs, useful errors, and a bounded text or structured result. Its result must remain meaningful when no UI is rendered.
2. Register a `ui://` resource containing the app HTML. Link the tool to it with `_meta.ui.resourceUri`, and serve the resource with the SDK's MCP App HTML MIME type. Keep tool data and HTML separate. Use the installed [`@modelcontextprotocol/ext-apps` server API](https://github.com/modelcontextprotocol/ext-apps/blob/main/src/server/index.ts) that matches the project's installed MCP SDK; do not mix v1 and v2 imports from different examples.
3. In the view, register input, result, host-context and teardown handlers needed by this task **before** `App.connect()`. Render from tool result data. Send a user selection through the host bridge; call a server tool for server-owned actions. Treat the iframe as untrusted presentation: validate again on the server and keep credentials there.
4. Bundle the view as self-contained HTML or otherwise follow the target host's resource and CSP rules. Apply host theme and size when supported. Add network origins only when needed and check the resource metadata location for the SDK version in use. Read [app details](references/app-contract.md) for lifecycle, state and payload branches.

The official [vanilla](https://github.com/modelcontextprotocol/ext-apps/tree/main/examples/basic-server-vanillajs) and [React](https://github.com/modelcontextprotocol/ext-apps/tree/main/examples/basic-server-react) examples are starting points; inspect the version matching the project's dependencies. React's hook is a convenience, not a reason to migrate an existing view. Local stdio and remote HTTP deployments use the same app linkage but different server transport and installation checks.

## Verify the actual contract

Run the project's build and focused tests. Through an MCP client, list the tool, call it with valid and invalid input, read the linked `ui://` resource, and check URI and MIME type. In an Apps-capable host or the official [basic host](https://github.com/modelcontextprotocol/ext-apps/tree/main/examples/basic-host), check the real view receives the result, handles a user action, applies theme changes, and tears down cleanly. Also call the same tool from a terminal or other client without Apps support: its text or structured result should explain the outcome without the view. Do not infer host behavior from a browser-only preview. Report the host, SDK versions, commands run, and any untested host path.

For a new app, stop after that single working slice. Add polling, large payload handling, app-only helper tools, fullscreen, or external network access only when the user task needs them. The [official patterns](https://github.com/modelcontextprotocol/ext-apps/blob/main/docs/patterns.md) document those branches.
