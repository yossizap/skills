"""Run upstream angr MCP tools over stdio with an explicit real project."""
import argparse
import logging
from pathlib import Path

from angr_mcp_plugin.mcp_server import AngrEmbeddedMCPServer, ServerConfig
from angr_mcp_plugin.session_state import SessionState


def create_server(binary=None):
    logging.getLogger("angr").setLevel(logging.WARNING)
    logging.getLogger("cle").setLevel(logging.WARNING)
    state = SessionState()
    server = AngrEmbeddedMCPServer(state, ServerConfig(transport="stdio"))

    @server.mcp.tool()
    def am_load_program(binary_path: str) -> dict:
        """Bind a real local binary for subsequent analysis and GUI-independent tools."""
        import angr

        path = Path(binary_path).expanduser().resolve(strict=True)
        if not path.is_file():
            raise ValueError("binary_path must identify a file")
        project = angr.Project(str(path), auto_load_libs=False)
        state.set_project(project)
        return {
            "path": str(path),
            "architecture": project.arch.name,
            "entry": hex(project.entry),
            "auto_load_libs": False,
        }

    if binary:
        am_load_program(binary)
    return server


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary")
    args = parser.parse_args()
    server = create_server(args.binary)
    server.mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
