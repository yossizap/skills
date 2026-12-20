# SPDX-License-Identifier: Apache-2.0
"""Offline integration checks for optional local code-search command links."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / "scripts/install-code-search.sh"
COMMANDS = (
    "zoekt",
    "zoekt-git-index",
    "scip",
    "scip-clang",
    "scip-python",
    "scip-typescript",
    "codegraph",
)


class SearchInstallTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.home = self.root / "home"
        self.bin = self.home / ".local/bin"
        self.bin.mkdir(parents=True)
        self.other = self.bin / "my-unrelated-tool"
        self.other.write_text("#!/bin/sh\necho original\n")
        self.other.chmod(0o755)
        node = self.bin / "node"
        node.write_text('#!/bin/sh\n[ "$1" = -e ]\n')
        node.chmod(0o755)
        self.checkout = self.root / "checkout"
        scripts = self.checkout / "scripts"
        scripts.mkdir(parents=True)
        shutil.copy2(INSTALL, scripts / INSTALL.name)
        self.stage_log = self.root / "stage.log"
        stage = scripts / "stage-code-search.sh"
        stage.write_text('#!/bin/sh\nprintf "%s\\n" "$*" >> "$STAGE_LOG"\n')
        stage.chmod(0o755)
        store = self.checkout / ".local/code-search-tools"
        for name in COMMANDS:
            if name in ("scip-python", "scip-typescript"):
                target = store / "node/node_modules/.bin" / name
            elif name == "codegraph":
                target = store / "codegraph-1.6.7/bin/codegraph"
            else:
                target = store / "bin" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(
                '#!/bin/sh\nprintf "%s|%s|%s\\n" "$(basename "$0")" '
                '"${CODEGRAPH_TELEMETRY-unset}" "$*" >> "$COMMAND_LOG"\n'
            )
            target.chmod(0o755)
        self.command_log = self.root / "commands.log"
        self.env = dict(
            os.environ,
            HOME=str(self.home),
            STAGE_LOG=str(self.stage_log),
            COMMAND_LOG=str(self.command_log),
            PATH=str(self.bin) + os.pathsep + os.environ.get("PATH", ""),
        )

    def run_install(self):
        return subprocess.run(
            ["bash", str(self.checkout / "scripts/install-code-search.sh"), "offline"],
            env=self.env,
            capture_output=True,
            text=True,
            timeout=15,
        )

    def test_offline_links_telemetry_and_rerun(self):
        for run in (1, 2):
            with self.subTest(run=run):
                result = self.run_install()
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(self.stage_log.read_text().splitlines(), ["offline"] * run)
                for command in COMMANDS:
                    installed = self.bin / command
                    self.assertTrue(installed.exists(), command)
                    self.assertTrue(os.access(installed, os.X_OK), command)
                self.assertEqual(self.other.read_text(), "#!/bin/sh\necho original\n")
                self.assertTrue(os.access(self.other, os.X_OK))

        subprocess.run(
            [str(self.bin / "codegraph"), "--version"],
            env=self.env,
            check=True,
            capture_output=True,
            text=True,
            timeout=5,
        )
        calls = self.command_log.read_text().splitlines()
        self.assertEqual(calls.count("codegraph|0|--version"), 3)
        self.assertEqual(calls.count("scip-clang|unset|--version"), 2)
        self.assertEqual(len(calls), 5)


if __name__ == "__main__":
    unittest.main()
