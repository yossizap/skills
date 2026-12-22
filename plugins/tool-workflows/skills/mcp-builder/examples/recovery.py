"""Run without arguments. Only the disposable child server injects a crash."""

import asyncio
import os
from pathlib import Path
import sqlite3
import sys
import tempfile
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.server.fastmcp import FastMCP

server = FastMCP("recovery-demo")


@server.tool()
def step(operation: str, channel: str, revision: int) -> str:
    """Read or commit a synthetic local channel. No external effects."""
    if operation != "demo" or revision != 1 or channel not in ("A", "B", "read"):
        return "rejected"
    with sqlite3.connect("demo.db") as db:
        db.execute("create table if not exists done(channel text primary key)")
        if channel == "read":
            return (
                "".join(
                    r[0]
                    for r in db.execute("select channel from done order by channel")
                )
                or "empty"
            )
        result = db.execute("insert or ignore into done values (?)", (channel,))
    if not result.rowcount:
        return "duplicate"
    if channel == "A":
        os._exit(17)
    return "committed"


async def exercise(folder, crash):
    params = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).resolve()), "serve"],
        cwd=folder,
    )
    async with (
        stdio_client(params) as (reader, writer),
        ClientSession(reader, writer) as session,
    ):
        await session.initialize()

        async def call(channel, revision=1):
            reply = await session.call_tool(
                "step", {"operation": "demo", "channel": channel, "revision": revision}
            )
            assert not reply.isError
            return reply.content[0].text

        if crash:
            assert await call("read") == "empty"
            try:
                await call("A")
            except Exception as exc:
                print("Reply unavailable:", type(exc).__name__)
                return
            raise AssertionError("expected lost reply")
        assert await call("read") == "A"
        assert await call("B", 0) == "rejected"
        assert await call("read") == "A"
        assert await call("B") == "committed"
        assert await call("B") == "duplicate"
        assert await call("read") == "AB"
        print("Recovered A, completed B once")


async def main():
    with tempfile.TemporaryDirectory() as folder:
        for crash in (True, False):
            await asyncio.wait_for(exercise(folder, crash), 20)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    if sys.argv[1:] == ["serve"]:
        server.run(transport="stdio")
    else:
        asyncio.run(main())
