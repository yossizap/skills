# SPDX-License-Identifier: Apache-2.0
"""Offline contract checks for the optional Zoekt wrapper."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/code-search.py"


class CodeSearchTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.store = self.root / "tools"
        binary = self.store / "bin"
        binary.mkdir(parents=True)
        indexer = binary / "zoekt-git-index"
        indexer.write_text(
            '#!/bin/sh\nmkdir -p "$2"\nprintf "test shard\\n" > "$2/mock.zoekt"\n'
        )
        indexer.chmod(0o755)
        query = binary / "zoekt"
        query.write_text(
            '#!/bin/sh\nprintf "a.py:1:first\\na.py:2:second\\na.py:3:third\\n"\n'
        )
        query.chmod(0o755)
        self.repo = self.make_repo("project")

    def make_repo(self, name):
        repo = self.root / name
        repo.mkdir()
        for command in (
            ("init", "-q"),
            ("config", "user.email", "test@example.invalid"),
            ("config", "user.name", "Test"),
        ):
            subprocess.run(["git", "-C", str(repo), *command], check=True)
        (repo / "a.py").write_text("first\n")
        subprocess.run(["git", "-C", str(repo), "add", "a.py"], check=True)
        subprocess.run(["git", "-C", str(repo), "commit", "-qm", "seed"], check=True)
        return repo

    def call(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *map(str, args)],
            env=dict(os.environ, CODE_SEARCH_STORE=str(self.store)),
            capture_output=True,
            text=True,
        )

    def test_refresh_freshness_and_bounded_query(self):
        self.assertEqual(self.call("index", "demo", self.repo).returncode, 0)
        self.assertEqual(self.call("status", "demo").returncode, 0)
        result = self.call("query", "demo", "first", "--limit", "2")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), ["a.py:1:first", "a.py:2:second"])
        self.assertIn("result limit reached", result.stderr)
        (self.repo / "a.py").write_text("changed\n")
        self.assertIn("stale index", self.call("query", "demo", "first").stderr)
        subprocess.run(["git", "-C", str(self.repo), "add", "a.py"], check=True)
        subprocess.run(
            ["git", "-C", str(self.repo), "commit", "-qm", "change"], check=True
        )
        self.assertEqual(self.call("index", "demo", self.repo).returncode, 0)
        self.assertEqual(self.call("status", "demo").returncode, 0)
        shard = self.store / "indexes/zoekt/demo/mock.zoekt"
        prior = shard.stat()
        shard.write_text("bad! shard\n")
        os.utime(shard, ns=(prior.st_atime_ns, prior.st_mtime_ns))
        self.assertIn("shard hashes differ", self.call("status", "demo").stderr)

    def test_rejects_unsafe_names_and_repo_reuse(self):
        for name in (".", "..", "a/b"):
            with self.subTest(name=name):
                self.assertNotEqual(self.call("index", name, self.repo).returncode, 0)
        self.assertEqual(self.call("index", "demo", self.repo).returncode, 0)
        other = self.make_repo("other")
        self.assertIn("another repository", self.call("index", "demo", other).stderr)


if __name__ == "__main__":
    unittest.main()
