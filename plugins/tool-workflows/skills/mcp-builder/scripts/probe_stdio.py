#!/usr/bin/env python3
"""Bounded, read-only by default MCP stdio probe using the installed Python SDK.

Example: uv run --no-project --python 3.12 --with 'mcp>=1,<2' python \
  scripts/probe_stdio.py --server examples/echo_server.py --exercise-echo
"""
import argparse
import asyncio
import importlib.metadata
import json
import pathlib
import sys
import time


def byte_count(value):
    """UTF-8 JSON bytes for comparable local payload accounting, not wire bytes or tokens."""
    return len(json.dumps(value, ensure_ascii=False, sort_keys=True, default=str).encode("utf-8"))


async def discover(session, max_pages=8, max_tools=200, timeout=5.0):
    tools = []
    seen = set()
    cursor = None
    request_bytes = response_bytes = 0
    start = time.monotonic()
    for _ in range(max_pages):
        request_bytes += byte_count({"method": "tools/list", "params": {} if cursor is None else {"cursor": cursor}})
        result = await asyncio.wait_for(session.list_tools(cursor=cursor), timeout=timeout)
        response_bytes += byte_count(result.model_dump(mode="json", by_alias=True, exclude_none=True))
        tools.extend({"name": tool.name, "description": tool.description or ""} for tool in result.tools)
        if len(tools) > max_tools:
            raise ValueError("tool count exceeds max-tools")
        next_cursor = result.nextCursor
        if next_cursor is None:
            return {"tools": tools, "pages": len(seen) + 1, "elapsed_ms": round((time.monotonic() - start) * 1000, 2),
                    "request_json_bytes": request_bytes, "response_json_bytes": response_bytes,
                    "byte_metric": "UTF-8 JSON approximation; not wire bytes or tokens"}
        if next_cursor in seen:
            raise ValueError("repeated pagination cursor")
        seen.add(next_cursor)
        cursor = next_cursor
    raise ValueError("tool pagination exceeds max-pages")


async def call_bounded(session, name, arguments, timeout):
    request_bytes = byte_count({"method": "tools/call", "params": {"name": name, "arguments": arguments}})
    start = time.monotonic()
    try:
        result = await asyncio.wait_for(session.call_tool(name, arguments=arguments), timeout=timeout)
    except asyncio.TimeoutError:
        return {"tool": name, "timed_out": True, "elapsed_ms": round((time.monotonic() - start) * 1000, 2),
                "request_json_bytes": request_bytes, "response_json_bytes": 0, "is_error": None}
    data = result.model_dump(mode="json", by_alias=True, exclude_none=True)
    return {"tool": name, "timed_out": False, "elapsed_ms": round((time.monotonic() - start) * 1000, 2),
            "request_json_bytes": request_bytes, "response_json_bytes": byte_count(data),
            "is_error": bool(result.isError), "content": data.get("content", [])}


def validate_echo_calls(calls):
    valid, invalid = calls
    if valid["timed_out"] or valid["is_error"] or not any(
            item.get("type") == "text" and item.get("text") == "probe" for item in valid.get("content", [])):
        raise ValueError("echo valid call did not return the expected text")
    if invalid["timed_out"] or not invalid["is_error"]:
        raise ValueError("echo invalid input did not return a tool validation error")


async def probe(server, max_pages, max_tools, timeout, exercise_echo):
    try:
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
    except ImportError as exc:
        raise RuntimeError("Install the Python MCP SDK in this interpreter before probing") from exc
    params = StdioServerParameters(command=sys.executable, args=[str(server)], cwd=str(server.parent))
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            initialized = await asyncio.wait_for(session.initialize(), timeout=timeout)
            result = {"server": str(server), "protocol_version": initialized.protocolVersion, "sdk_version": importlib.metadata.version("mcp"),
                      "discovery": await discover(session, max_pages, max_tools, timeout)}
            if exercise_echo:
                names = {tool["name"] for tool in result["discovery"]["tools"]}
                if "echo" not in names:
                    raise ValueError("echo tool was not discovered")
                result["calls"] = [await call_bounded(session, "echo", {"value": "probe"}, timeout),
                                   await call_bounded(session, "echo", {"value": 3}, timeout)]
                validate_echo_calls(result["calls"])
            return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--server", required=True, type=pathlib.Path, help="local Python stdio server file")
    parser.add_argument("--max-pages", type=int, default=8)
    parser.add_argument("--max-tools", type=int, default=200)
    parser.add_argument("--timeout", type=float, default=5.0, help="seconds per SDK operation")
    parser.add_argument("--exercise-echo", action="store_true", help="explicitly call the echo fixture with valid and invalid input")
    args = parser.parse_args(argv)
    server = args.server.resolve()
    if not server.is_file() or server.suffix != ".py":
        parser.error("server must be an existing local Python file")
    if args.max_pages < 1 or args.max_tools < 1 or args.timeout <= 0:
        parser.error("limits and timeout must be positive")
    try:
        print(json.dumps(asyncio.run(probe(server, args.max_pages, args.max_tools, args.timeout, args.exercise_echo)), indent=2))
    except (RuntimeError, ValueError, asyncio.TimeoutError) as exc:
        parser.exit(1, "probe failed: {}\n".format(exc))


if __name__ == "__main__":
    main()
