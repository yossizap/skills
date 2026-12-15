---
name: reverse-engineer-anything
description: Investigate shipped binaries, packages or requested runtime behavior with REA and an available provider; use source tools for ordinary repository analysis.
metadata:
  version: '63'
  tool_count: 285
---

> **Xué ér bù sī zé wǎng, sī ér bù xué zé dài** — 学而不思则罔，思而不学则殆

Combine source knowledge with critical examination of assumptions.

# REA investigations

Use REA when the answer depends on a shipped binary/package, requested runtime evidence or behavior not established by available source. Ordinary repository analysis can use source tools directly.

Choose a target and question first. Use the connected server's actual tool names and schemas; match the workflow to its installed version. For native code, REA's Ghidra provider can work headlessly; direct GhidraMCP operates on the selected analysis program. Decompiler output and modeled execution are evidence with limits, not original source or an automatic proof of behavior.

Read only the relevant section of [the detailed investigation guide](references/rea-workflows.md): native code, managed/packaged apps, JavaScript/Electron, firmware, runtime capture, or explicitly requested agent-environment reconstruction. Agent-environment creation is a separate requested deliverable, not a prerequisite to understanding a binary.

When tools/providers are absent or fail, read [connection and recovery](references/connection-and-recovery.md). Repair the observed blocker within the existing authorization. Do not run setup, a global doctor sweep, or engine installation before every investigation. Preserve target identity and retrieve enough underlying evidence to substantiate the conclusion.
