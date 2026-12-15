from __future__ import annotations

import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
CONVERTER = REPO_ROOT / "scripts" / "convert_drawio_to_vsdx.sh"
EXPORTER = REPO_ROOT / "scripts" / "export_vsdx.js"


class ConverterCliTests(unittest.TestCase):
    def run_converter(
        self, *args: str, env: dict[str, str] | None = None
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["bash", str(CONVERTER), *args],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=False,
            env=env,
        )

    def test_help_succeeds_without_an_input_file(self) -> None:
        result = self.run_converter("--help")

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("Usage:", result.stdout)

    def test_invalid_timeout_is_rejected_before_browser_launch(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            input_path = root / "input.drawio"
            input_path.write_text("<mxfile><diagram/></mxfile>", encoding="utf-8")
            browser_marker = root / "browser-started"
            fake_node = root / "node"
            fake_node.write_text(
                "#!/bin/sh\n"
                f"touch {str(browser_marker)!r}\n"
                "exit 0\n",
                encoding="utf-8",
            )
            fake_node.chmod(0o755)
            env = os.environ.copy()
            env["DRAWIO_VISIO_NODE"] = str(fake_node)

            result = self.run_converter(
                str(input_path),
                str(root / "output.vsdx"),
                "--timeout",
                "not-a-number",
                "--no-download",
                "--cache-dir",
                str(root / "missing-cache"),
                env=env,
            )

            self.assertEqual(result.returncode, 2, msg=result.stderr)
            self.assertRegex(result.stderr, r"(?i)timeout.*positive.*integer")
            self.assertFalse(browser_marker.exists(), "browser launcher was invoked")

    def test_invalid_output_extension_does_not_create_its_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            input_path = root / "input.drawio"
            input_path.write_text("<mxfile><diagram/></mxfile>", encoding="utf-8")
            output_dir = root / "should-not-exist"

            result = self.run_converter(
                str(input_path), str(output_dir / "output.txt")
            )

            self.assertNotEqual(result.returncode, 0)
            self.assertIn(".vsdx", result.stderr)
            self.assertFalse(output_dir.exists())

    def test_missing_cache_does_not_create_output_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            input_path = root / "input.drawio"
            input_path.write_text("<mxfile><diagram/></mxfile>", encoding="utf-8")
            output_dir = root / "should-not-exist"

            result = self.run_converter(
                str(input_path),
                str(output_dir / "output.vsdx"),
                "--no-download",
                "--cache-dir",
                str(root / "missing-cache"),
            )

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("cache missing", result.stderr)
            self.assertFalse(output_dir.exists())

    def test_python3_is_checked_before_setup_or_browser_work(self) -> None:
        source = CONVERTER.read_text(encoding="utf-8")
        python_check = re.search(r"command\s+-v\s+python3\b", source)

        self.assertIsNotNone(python_check, "wrapper must explicitly check python3")
        assert python_check is not None
        setup_or_browser_offsets = [
            source.index("git clone"),
            source.index('"$NODE_BIN" "$SKILL_DIR/scripts/export_vsdx.js"'),
        ]
        self.assertLess(python_check.start(), min(setup_or_browser_offsets))

    def test_cached_engine_requires_a_clean_git_worktree(self) -> None:
        source = CONVERTER.read_text(encoding="utf-8")

        self.assertRegex(
            source,
            r"git\s+-C\s+\"\$CACHE_DIR\"\s+status\s+--porcelain\s+--untracked-files=all",
        )
        self.assertIn("cache has modified or untracked files", source)

    def test_incomplete_cache_is_rejected_instead_of_overwritten(self) -> None:
        source = CONVERTER.read_text(encoding="utf-8")

        self.assertIn("incomplete diagrams.net cache", source)
        self.assertRegex(source, r"\[\[\s+-e\s+\"\$CACHE_DIR\"")

    def test_cache_initialization_uses_an_atomic_lock(self) -> None:
        source = CONVERTER.read_text(encoding="utf-8")

        self.assertRegex(source, r"mkdir\s+\"\$CACHE_LOCK_DIR\"")
        self.assertIn("cache initialization is already in progress", source)


class BrowserIsolationSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.source = EXPORTER.read_text(encoding="utf-8")

    def test_http_routing_allows_only_the_exact_local_origin(self) -> None:
        origin_assignment = re.search(
            r"const\s+([A-Za-z_$][\w$]*Origin)\s*=\s*new URL\(appUrl\)\.origin",
            self.source,
        )
        self.assertIsNotNone(
            origin_assignment, "exporter must derive the allowed origin from appUrl"
        )
        assert origin_assignment is not None
        origin_name = re.escape(origin_assignment.group(1))
        self.assertRegex(
            self.source,
            rf"url\.origin\s*===\s*{origin_name}\b",
        )
        self.assertNotRegex(
            self.source,
            r"url\.hostname\s*===\s*[\"']127\.0\.0\.1[\"']",
        )

    def test_service_workers_are_blocked(self) -> None:
        self.assertRegex(
            self.source,
            r"serviceWorkers\s*:\s*[\"']block[\"']",
        )

    def test_non_local_websockets_are_blocked(self) -> None:
        self.assertRegex(self.source, r"\.routeWebSocket\s*\(")
        self.assertRegex(self.source, r"\.close\s*\(")

    def test_browser_discovery_uses_playwright_executable_path(self) -> None:
        self.assertIn("chromium.executablePath()", self.source)

    def test_browser_discovery_respects_playwright_browsers_path(self) -> None:
        self.assertRegex(self.source, r"process\.env\.PLAYWRIGHT_BROWSERS_PATH\b")

    def test_browser_discovery_searches_path_for_common_executables(self) -> None:
        self.assertRegex(self.source, r"process\.env\.PATH\b")
        self.assertRegex(
            self.source,
            r"google-chrome|chromium|msedge|Microsoft Edge|Google Chrome",
        )


if __name__ == "__main__":
    unittest.main()
