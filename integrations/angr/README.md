# angr MCP integration

The configured OpenCode local server uses the upstream sandbornm/angr_mcp tools over stdio. serve.py adds am_load_program to bind a real binary for headless operation. It uses the installed Python environment under ../angr-mcp/.venv and the upstream revision recorded in upstream-revision.txt.

Start an analysis with am_load_program, then am_get_current_program. Symbolic tools also accept binary_path overrides. The GUI plugin source remains available for a separate angr-management installation.

The upstream development launcher binds a placeholder binary. The configured adapter instead starts without a project and loads the user's explicit file. am_angr_explore uses full_init_state and a fixed 128-byte symbolic stdin. Use an explicit Python harness when the input/state model differs. Replay solved inputs in a concrete fixture.

## Reproduction

Clone https://github.com/sandbornm/angr_mcp into ../angr-mcp and check out the revision in upstream-revision.txt. From this directory, create the environment and install the pinned dependencies and source.

    uv venv --python python3.12 ../angr-mcp/.venv
    uv pip install --python ../angr-mcp/.venv/bin/python -r requirements.lock ../angr-mcp

The runtime is pinned to the angr 9.x line used by this plugin. The installed angr 10 distribution lacked the claripy import expected by the upstream exploration tool. The lock records the tested compatible environment.

The configured command is the environment's Python followed by this directory's serve.py. No shell activation or remote service is needed. Transfer wheels for requirements.lock and the plugin source when staging another offline host.

## Evidence

Upstream unit tests passed. A separate stdio MCP check loads a real ELF, builds its CFG, solves for stdin that reaches a named function and replays the input against the executable. The retained local test result is recorded in the collection's import report. A modeled path remains conditional on its external-call models.
