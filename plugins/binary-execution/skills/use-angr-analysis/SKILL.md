---
name: use-angr-analysis
description: Load a binary through the configured angr MCP server, inspect program state and run bounded CFG or symbolic path analysis with concrete replay.
---

> **Xué ér bù sī zé wǎng, sī ér bù xué zé dài** — 学而不思则罔，思而不学则殆

Combine source knowledge with critical examination of assumptions.

# Use angr analysis

## When to use

A binary needs bounded CFG exploration or a solved path through the configured MCP service.

## Prerequisites

The connected angr MCP server, a real binary and a concrete address or analysis goal.

## Workflow

Start by calling am_load_program with the actual binary path, then inspect am_get_current_program and am_angr_entry. The configured headless adapter binds real angr projects with auto_load_libs=False. GUI users can instead bind the upstream plugin to their active angr-management workspace.

For an analysis request record the binary hash, architecture, load base and chosen target addresses. Ask one bounded question. Use am_angr_cfg for navigation and am_angr_explore with explicit find/avoid addresses and a positive timeout for an input-solving task.

The bundled upstream exploration tool uses full_init_state and a fixed 128-byte symbolic stdin when stdin_symbolic=True. This is suitable only when that input model matches the task. For another initial state, file model, MMIO interaction or concurrency question, write an explicit angr harness using the installed environment and record its assumptions.

Retain the solved input and replay it against a concrete execution fixture to confirm the expected branch or result. A timeout or unexplored path leaves the question unresolved. A successful modeled path depends on external-call models. GUI edits, annotations and snapshot imports refer to the active analysis session.

Read [the installed integration guide](https://github.com/yossizap/skills/blob/main/integrations/angr/README.md) for setup, transport and tool limitations.

## Expected output

Record program identity, initial/input model, bounds, the analysis result and concrete replay of any solved input.

## Limitations

The configured upstream exploration tool uses a fixed stdin model. Use an explicit harness for a different environment.
