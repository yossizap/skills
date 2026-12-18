# SPDX-License-Identifier: Apache-2.0
import unittest
from evaluations.handoff.local_shell import action


class LocalShellTests(unittest.TestCase):
    def test_inner_markdown(self):
        script = "cat > README.md <<'EOF'\n```sh\nrun\n```\nEOF"
        for msg in ["RUN\n" + script, "```bash\n" + script + "\n```"]:
            self.assertEqual(action(msg), ("run", script))

    def test_control_lines(self):
        self.assertEqual(action("RUN\necho DONE"), ("run", "echo DONE"))
        self.assertEqual(action("DONE\nverified"), ("done", "verified"))
        for msg in ["I am DONE", "RUN", "```bash\necho partial"]:
            self.assertEqual(action(msg)[0], "retry")

    def test_unchanged_action_stops_and_preserves_request(self):
        import tempfile
        from pathlib import Path
        from unittest.mock import patch
        from evaluations.handoff import local_shell

        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            (dest / "out").mkdir()

            def answer(*_):
                return {"answer": "RUN\nfalse", "stop": "stop"}

            with patch.object(
                local_shell, "generate", side_effect=answer
            ), patch.object(local_shell, "shell", return_value="Exit 1"):
                row = local_shell.trial(dest, "Fix the parser", "Builder", False)
            self.assertEqual(row["last_action"], "repeated")
            self.assertFalse(row["done"])
            self.assertEqual(len(row["calls"]), 2)
            for msg in row["messages"]:
                if msg["role"] == "user":
                    self.assertIn("Fix the parser", msg["content"])

    def test_empty_maintenance_run_fails(self):
        import subprocess
        import sys
        import tempfile
        from pathlib import Path

        script = (
            Path(__file__).resolve().parents[1]
            / "evaluations/handoff/grade_maintenance.py"
        )
        with tempfile.TemporaryDirectory() as empty:
            result = subprocess.run(
                [sys.executable, str(script), empty], capture_output=True, text=True
            )
        self.assertEqual(result.returncode, 1)
        self.assertIn("Missing trials", result.stdout)
