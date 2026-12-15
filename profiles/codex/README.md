# Native Codex personalities

Seven standalone agent definitions install under `$CODEX_HOME/agents/`. Seven primary role profiles and a reversing-session preset install beside config.toml. Select a primary personality with `codex -p engineering-orchestrator`, `engineering-builder`, `engineering-planner`, `engineering-designer`, `engineering-researcher`, `engineering-reviewer` or `engineering-reverse-engineer`.

```sh
python3 scripts/install.py --host codex --profiles
codex -p engineering-orchestrator
```

Definitions reuse the maintained role text and pinyin cues without imposing a model, provider or reasoning setting. Researcher/reviewer can use read-only shell commands to inspect source, since Codex commonly exposes repository reading through shell tools. Primary research/review/planner/designer profiles request the read-only sandbox. Spawned agents inherit the parent's permissions and MCP configuration; role instructions cannot enforce OpenCode's per-tool allowlists or planner spawn allowlist. Managed policy and command-line overrides still apply.

Regenerate after changing canonical role text with `python3 scripts/sync-codex-profiles.py`.

[Official Codex agent schema](https://learn.chatgpt.com/docs/agent-configuration/subagents) · [Configuration profiles](https://learn.chatgpt.com/docs/config-file/config-reference)

For tools with any persona, run `codex-reverse` (or `reverse-tools --host codex`). Native arguments are forwarded, so `codex-reverse -p engineering-planner` retains the planner persona and enables REA/Ghidra for that session. No global config is changed.

`reverse-engineer` additionally selects the reverse-engineer persona. The older `engineering-reversing` profile remains an alias for that explicit persona. Commands are installed into `~/.local/bin` by `--profiles`.
