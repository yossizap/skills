# MCP App contract checks

Read this when the task needs a branch beyond a simple tool result and view.

- **Linkage:** The tool's `_meta.ui.resourceUri` names the registered `ui://` resource. Read the resource through MCP and inspect its HTML MIME type. The tool response still carries ordinary `content` or structured data for non-UI clients.
- **Lifecycle:** Register `App` handlers before connecting. Check initial input/result, later result updates, host context changes and teardown as applicable. A browser mock helps layout work; a real Apps host checks bridge messages and sandbox behavior.
- **Actions:** The view may request another tool call, but server-side authorization and input validation own the effect. Use host-mediated navigation or downloads rather than assuming ordinary popup behavior.
- **State:** Decide what happens if the host rerenders, reconnects or sends a new tool result. Keep durable work on the server under stable IDs; do not rely on iframe memory for an asynchronous operation.
- **Payloads:** Keep results bounded. For large media or updates, use a server tool/resource or pagination instead of embedding all data in the first result. If polling is required, stop timers when hidden or torn down.
- **CSP:** A resource is rendered in a sandbox. Check whether scripts, images and network origins are packaged or declared in the versioned resource metadata. Verify CSP errors in the iframe console during a real host test.

Primary implementation sources: [MCP Apps server helpers](https://github.com/modelcontextprotocol/ext-apps/blob/main/src/server/index.ts), [App lifecycle](https://github.com/modelcontextprotocol/ext-apps/blob/main/src/app.ts), and [patterns](https://github.com/modelcontextprotocol/ext-apps/blob/main/docs/patterns.md). Resolve API signatures against the installed package before copying an example.
