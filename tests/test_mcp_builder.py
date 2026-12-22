"""Offline MCP stdio probe checks; SDK restart check runs when installed."""
import asyncio
import importlib.util
import pathlib
import unittest
from types import SimpleNamespace


SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "plugins/tool-workflows/skills/mcp-builder/scripts/probe_stdio.py"
SPEC = importlib.util.spec_from_file_location("probe_stdio", SCRIPT)
probe = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(probe)


class Result:
    def __init__(self, tools=None, cursor=None, is_error=False, content=None):
        self.tools = tools or []
        self.nextCursor = cursor
        self.isError = is_error
        self.content = content or []

    def model_dump(self, **_):
        return {"tools": [{"name": t.name, "description": t.description} for t in self.tools],
                "nextCursor": self.nextCursor, "isError": self.isError, "content": self.content}


class Session:
    def __init__(self, pages, call_result=None, delay=0):
        self.pages = pages
        self.cursors = []
        self.call_result = call_result or Result(content=[{"type": "text", "text": "probe"}])
        self.delay = delay

    async def list_tools(self, cursor=None):
        self.cursors.append(cursor)
        return self.pages[cursor]

    async def call_tool(self, name, arguments=None):
        await asyncio.sleep(self.delay)
        return self.call_result


class ProbeTests(unittest.TestCase):
    def test_discovery_paginates_and_counts_bytes_not_tokens(self):
        pages = {None: Result([SimpleNamespace(name="one", description="first")], "more"),
                 "more": Result([SimpleNamespace(name="two", description="second")])}
        session = Session(pages)
        result = asyncio.run(probe.discover(session, max_pages=2))
        self.assertEqual(session.cursors, [None, "more"])
        self.assertEqual([tool["name"] for tool in result["tools"]], ["one", "two"])
        self.assertEqual(result["pages"], 2)
        self.assertGreater(result["response_json_bytes"], 0)
        self.assertNotIn("tokens", result)

    def test_discovery_treats_empty_cursor_as_opaque_and_enforces_limits(self):
        pages = {None: Result(cursor=""), "": Result([SimpleNamespace(name="ok", description="ok")])}
        session = Session(pages)
        asyncio.run(probe.discover(session))
        self.assertEqual(session.cursors, [None, ""])
        with self.assertRaisesRegex(ValueError, "max-pages"):
            asyncio.run(probe.discover(Session(pages), max_pages=1))
        with self.assertRaisesRegex(ValueError, "max-tools"):
            asyncio.run(probe.discover(Session(pages), max_tools=0))

    def test_discovery_rejects_repeated_cursor(self):
        pages = {None: Result(cursor="again"), "again": Result(cursor="again")}
        with self.assertRaisesRegex(ValueError, "repeated pagination cursor"):
            asyncio.run(probe.discover(Session(pages)))

    def test_call_preserves_domain_error_for_invalid_input(self):
        session = Session({}, Result(is_error=True, content=[{"type": "text", "text": "invalid value"}]))
        result = asyncio.run(probe.call_bounded(session, "echo", {"value": 3}, 1))
        self.assertTrue(result["is_error"])
        self.assertFalse(result["timed_out"])
        self.assertEqual(result["content"][0]["text"], "invalid value")

    def test_call_timeout_is_distinct_from_tool_error(self):
        session = Session({}, delay=0.05)
        result = asyncio.run(probe.call_bounded(session, "echo", {"value": "probe"}, 0.001))
        self.assertTrue(result["timed_out"])
        self.assertIsNone(result["is_error"])
        self.assertEqual(result["response_json_bytes"], 0)

    def test_echo_validation_rejects_timeout_and_wrong_output(self):
        valid = {"timed_out": False, "is_error": False, "content": [{"type": "text", "text": "probe"}]}
        invalid = {"timed_out": False, "is_error": True, "content": [{"type": "text", "text": "invalid"}]}
        probe.validate_echo_calls([valid, invalid])
        with self.assertRaisesRegex(ValueError, "expected text"):
            probe.validate_echo_calls([{**valid, "content": [{"type": "text", "text": "wrong"}]}, invalid])
        with self.assertRaisesRegex(ValueError, "validation error"):
            probe.validate_echo_calls([valid, {**invalid, "timed_out": True}])


    def test_stdio_restart_after_commit(self):
        import importlib.util
        import subprocess
        import sys
        if importlib.util.find_spec("mcp") is None:
            self.skipTest("optional MCP SDK not installed")
        fixture = pathlib.Path(__file__).resolve().parents[1] / "skills/mcp-builder/examples/recovery.py"
        result = subprocess.run([sys.executable, str(fixture)], capture_output=True, text=True, timeout=50)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Reply unavailable: McpError", result.stdout)
        self.assertIn("Recovered A, completed B once", result.stdout)


if __name__ == "__main__":
    unittest.main()
