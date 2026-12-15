---
name: ce-compound
description: Capture a verified non-obvious lesson in an existing note, test, lint rule or standard; use extended corpus maintenance only when requested.
metadata:
  claude-argument-hint: '[optional: brief context, or refresh and a scope] [mode:refresh] [mode:non-interactive] [depth:lightweight|full]'
---

> **Wēn gù ér zhī xīn** — 温故而知新

Save the decision that changed the outcome, its evidence and the conditions under which it applies again.

# Capture a verified lesson

Record a verified lesson when it could prevent a repeat failure or save someone a lengthy investigation. Skip routine work and facts already clear from the code, tests or docs.

## Default: focused capture

1. Identify the non-obvious lesson and the evidence that established it. Check the relevant current code or result; preserve unresolved limits.
2. Check whether an existing note, test, lint rule or standard covers the problem. Update it where possible.
3. Choose the shortest useful record. A regression test may suffice. For a note, explain the symptom, cause, verified fix and when it applies. Link a reproducer if it helps someone check the diagnosis.
4. Run the test or lint rule, or check the note against the evidence. Report what changed, where to find it and what remains uncertain.

No vocabulary registry, session-history probe, subagent review, new instruction file, commit or PR is required for ordinary capture. Add those artifacts/actions only when the request or existing project workflow actually calls for them. Retain original requirements when the available evidence is partial.

## Extended maintenance

For an explicit multi-session investigation, corpus refresh, Compound Pack/schema integration or discoverability-maintenance task, consult the relevant sections of [the extended workflow](references/extended-workflow.md). Its structured forms, scripts and templates remain available. Read only the references needed for the selected operation. Existing project conventions take precedence over introducing a new documentation framework.
