# Current personalities

All seven profiles are maintained parts of this repository and installed in OpenCode. Orchestrator is the default primary agent. Builder, planner, designer, researcher, reviewer and reverse-engineer use `mode: all`, allowing direct user selection and delegated use.

| Profile | Responsibility |
|---|---|
| Orchestrator | Coordinate substantive work, review evidence and integration, delegate manual work/research/implementation; handle genuinely simple tasks directly |
| Builder | Implement coherent changes and verify their behavior |
| Planner | Produce evidence-backed plans; delegate bounded research questions to researcher subagents |
| Reverse engineer | Binary/firmware investigations with REA, Ghidra and bounded execution evidence |
| Designer | Define usable interactions and implementable design constraints |
| Researcher | Investigate primary evidence; no edits or delegation; approval-gated read-only shell inspection and isolated checks |
| Reviewer | Review concrete defects and evidence; no edits or delegation; approval-gated read-only shell inspection and isolated checks |

Planner denies editing and delegation to roles other than researcher. Designer denies editing and delegation. Researcher and reviewer allow approval-gated `bash` for read-only inspection and isolated checks that leave the checkout unchanged. Selection mode does not expand a profile’s tool permissions.

Coordinator/supervisor guidance maps to orchestrator, engineer to builder, advisor to research/design. The [shared Chinese guidance](../shared/chinese-engineering-principles.md) preserves earlier cues and interpretations. Historical profiles remain under paper-1 and paper-2. All seven roles belong to the maintained set; choose the ones needed for a task rather than requiring every role in every workflow.

## Codex

[Native Codex definitions](../codex/README.md) provide the same seven roles as standalone agents and selectable primary profiles. Use `python3 scripts/install.py --host codex --profiles`; primary selection is `codex -p engineering-orchestrator` (or another role). Codex subagent permissions inherit from the parent and cannot reproduce OpenCode per-tool restrictions through agent TOML alone.

## Personality versus tools

OpenCode Shift+Tab cycles selectable agents: these are the personalities above. `codex-reverse` and `opencode-reverse` start a session with REA/Ghidra enabled while preserving the selected/default personality. `reverse-tools --host codex` or `reverse-tools --host opencode` is the equivalent generic command. `reverse-engineer` explicitly selects the reverse-engineer persona as well. Existing role permissions continue to apply. Closing the session restores the normal tool defaults.
