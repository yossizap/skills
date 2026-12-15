# REA and Ghidra integration

REA supplies target-oriented binary/package investigation and a headless Ghidra provider. Direct GhidraMCP supplies the current Ghidra program's functions, decompilation, cross-references and annotations. Their roles overlap but are distinct: use REA for headless investigations and evidence; use direct GhidraMCP when operating an interactive Ghidra project. Neither is required for ordinary source development.

## Prerequisites and pinned versions

- REA: `rea-agents@7.1.0` from https://github.com/morluto/rea ; its package requires Node `^22.23.4 || ^24.22.1 || >=26.12.1`.
- GhidraMCP: https://github.com/LaurieWired/GhidraMCP at `1e980252087b2479a21b9ca6d82d5829538651a7`.
- Ghidra 12.2 or newer supported by REA, with the full JDK required by that installation. The exercised combination is Ghidra 12.2 and Java 25. Ghidra is available from https://github.com/NationalSecurityAgency/ghidra ; JDK binaries from https://github.com/adoptium/temurin25-binaries .
- Python 3.12 was used for GhidraMCP; `uv` can create its isolated environment.

Use the ordinary upstream URLs through an available GitHub mirror. External application/runtimes live outside the skills repository; do not add their installed dependency trees or binaries here. You can reuse existing installations.

Example package staging:

```sh
npm install --prefix "$HOME/.local/share/engineering-tools/rea" rea-agents@7.1.0
uv venv --python 3.12 "$HOME/.local/share/engineering-tools/ghidra-mcp"
uv pip install --python "$HOME/.local/share/engineering-tools/ghidra-mcp/bin/python"   'ghidra-mcp[headless] @ git+https://github.com/LaurieWired/GhidraMCP@1e980252087b2479a21b9ca6d82d5829538651a7'
```

Choose an installed supported Node and JDK. The setup command below accepts absolute paths so the GUI host does not depend on shell activation.

## Register the integrations

```sh
python3 scripts/install-integrations.py   --host codex --host opencode   --rea-node /absolute/path/to/node   --rea-entry /absolute/path/to/rea   --ghidra-command /absolute/path/to/ghidra-mcp   --ghidra-install-dir /absolute/path/to/ghidra   --java-home /absolute/path/to/jdk   --dry-run
```

Repeat without `--dry-run` to apply. Codex/OpenCode registrations are disabled in normal sessions by default; `--always-on` opts into global activation. Hosts can also be `claude` or `omp`. Install the selected clients first. For OMP named profiles, select the corresponding `PI_CODING_AGENT_DIR` explicitly. The script uses REA's setup-owned registration, then native Codex/OpenCode/Claude MCP commands or OMP's native JSON file. Existing model/API configuration is preserved. Backups are printed; a failed native registration may leave earlier successful registrations installed and should be repaired at the reported scope.

REA's workflow is already in the binary-execution bundle, so setup uses `--skill=false` to avoid duplicate copies. Install that bundle through the normal collection installer. Restart a running host to discover the registrations. The scoped installer expects the JSON emitted by the native OpenCode writer; if a pre-existing JSONC comment structure remains, it preserves the registration and asks for a manual disabled override rather than rewriting comments.

## Ghidra extension

The direct GUI server needs the GhidraMCP extension enabled in the Ghidra tool with a program open. Build it against the actual installed Ghidra rather than installing an extension for another release:

```sh
git clone https://github.com/LaurieWired/GhidraMCP.git /path/to/GhidraMCP
git -C /path/to/GhidraMCP checkout 1e980252087b2479a21b9ca6d82d5829538651a7
python3 scripts/build-ghidra-extension.py   --source /path/to/GhidraMCP --ghidra /path/to/ghidra   --java-home /path/to/jdk --output /path/to/build
```

Install the emitted ZIP using Ghidra's extension manager, restart Ghidra, enable GhidraMCPPlugin and open the intended program. Alternatively pass `--install-dir` with the actual Ghidra user `Extensions` directory; the builder refuses to overwrite an existing extension. A Snap application can have a different user settings directory from an ordinary/headless launch.

For GUI-independent direct analysis, `ghidra-mcp --headless --binary /absolute/target --extension-jar /path/to/build/GhidraMCP.jar --ghidra-install-dir /path/to/ghidra` starts against that explicit target. A temporary project is discarded on exit unless a persistent project/save option is selected. REA's headless provider does not require the GUI extension.

## Verification performed

Both MCP servers initialized locally. REA exposed 285 tools and direct GhidraMCP 28. Both decompiled a compiled C fixture and recovered `value * 3 + 7`; direct GhidraMCP also enumerated the binary's functions. This validates the Linux x86-64 headless paths, not every supported format or an interactive project's state. Registered GUI GhidraMCP can initialize before Ghidra is open, but its program tools require the GUI backend.

REA 7.1.0 records known Ghidra 12.2 decompiler limitations in its returned evidence. Consult those for affected switch-analysis claims; a decompiler output is not original source or a proof of behavior.

## Start a reversing session

```sh
codex-reverse
opencode-reverse
```

Codex applies session-only enable overrides for both servers while preserving any selected personality/profile. For example `codex-reverse -p engineering-planner` keeps the planner. OpenCode uses a private server with a temporary global configuration directory: it forks JSON/JSONC config documents, enables only these two servers without changing the default agent, and links supporting resources. The original config remains unchanged, and the temporary directory is cleaned up on exit. This avoids the ineffective inline override in the installed OpenCode 2.3.0 standalone path. Existing models/providers and other MCP servers remain inherited. Pass further host arguments after `--`. This keeps REA's 285-tool catalog out of ordinary development sessions. Claude and OMP use their selected native registration scope; the dedicated launcher currently targets Codex/OpenCode.

The short commands are installed by `scripts/install.py --profiles` into `~/.local/bin`. The older `engineering-reversing` profile and `start-reversing.py --host ...` entrypoints remain compatible.

`reverse-tools --host codex` and `reverse-tools --host opencode` are equivalent tool-only commands. `reverse-engineer` is the separate shortcut that explicitly selects the reverse-engineer persona.
