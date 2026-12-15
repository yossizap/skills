# Source and adaptations

- Source: https://github.com/anthropics/skills (revision `c82f95bc9d46711013adb11f692bcd915f559ce0`).

Adapted for this collection: packaging, a pinyin-first engineering cue, and any workflow changes recorded in `IMPORT.json`. Upstream license and notices remain applicable. These adaptations are independent of the upstream authors and imply no endorsement.

## Interface and evaluation decisions

- [OpenAI plugin skills](https://developers.openai.com/plugins/concepts/skills) and [shell with skills](https://developers.openai.com/blog/skills-shell-tips) informed the split between reusable procedures and executable capabilities. [OpenAI Responses MCP filtering](https://developers.openai.com/api/docs/guides/tools-connectors-mcp) is a client-specific option.
- [Anthropic tool design](https://www.anthropic.com/research/writing-tools-for-agents) and [code execution with MCP](https://www.anthropic.com/research/code-execution-with-mcp) informed compact results, discovery on demand and processing near the data. [Playwright's comparison](https://github.com/microsoft/playwright-mcp#playwright-mcp-vs-playwright-cli) illustrates why a shell-based workflow deserves a measured baseline.
- The [MCP project’s development guide](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/docs/2026-07-28/develop/build-with-agent-skills.mdx) points to [Anthropic’s MCP Server Dev](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/mcp-server-dev). Adapted its deployment questions, operation selection and optional packaging concepts into the existing skill.
- [MCP pagination](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination), [2025 tool results](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) and [2026 changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog) inform the revision-specific guidance. The stdio probe is a local smoke test. The [official conformance suite](https://github.com/modelcontextprotocol/conformance) has a separate scope.

## Optional offline references

The [source inventory](reference/SNAPSHOTS.json) records publisher locations and earlier snapshot identities. Use a matching local copy when available. The installer does not download these files.
