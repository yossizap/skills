import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / "scripts/install-routing.py"
spec = importlib.util.spec_from_file_location(
    "selection", ROOT / "evaluations/routing/run.py"
)
selection = importlib.util.module_from_spec(spec)
spec.loader.exec_module(selection)


class RoutingTests(unittest.TestCase):
    def test_fixture(self):
        rows = selection.cases()
        self.assertEqual(len(rows), 160)
        for area in {r[1] for r in rows}:
            self.assertEqual(sum(r[2] == "NONE" for r in rows if r[1] == area), 2)

    def test_independent_challenge(self):
        new = selection.cases(True)
        self.assertEqual(len(new), 48)
        self.assertEqual(selection.repeated_ids(new), {"challenge18"})
        for area in {r[1] for r in new}:
            self.assertEqual(sum(r[2] == "NONE" for r in new if r[1] == area), 1)

    def test_answer_keys(self):
        self.assertEqual(
            selection.parse("2. NONE\n1. cpu-performance:linux-perf", 2),
            ["linux-perf", "NONE"],
        )
        self.assertEqual(selection.parse("1) Presentations", 1), ["pptx"])
        for bad in ("1. a\n1. b", "2. b", "1. a or b"):
            with self.assertRaises(ValueError):
                selection.parse(bad, 2)

    def test_guidance_sources(self):
        self.assertEqual(selection.GUIDANCE["current"], selection.ROUTE)
        for name in ("first", "revision"):
            path = ROOT / f"evaluations/routing/results/{name}.md"
            self.assertEqual(selection.GUIDANCE[name], path)
            self.assertTrue(path.read_text().startswith("Choose"))
        help_text = subprocess.check_output(
            [sys.executable, str(ROOT / "evaluations/routing/run.py"), "--help"],
            text=True,
        )
        self.assertIn("--guidance {current,first,revision}", help_text)

    def test_published_scores(self):
        expected = {
            "first": "total 160 143 150 13 6",
            "revision": "total 160 142 153 13 2",
            "challenge": "total 47 43 46 3 0",
        }
        for name, total in expected.items():
            with self.subTest(name=name):
                command = [
                    sys.executable,
                    str(ROOT / "evaluations/routing/report.py"),
                    str(ROOT / f"evaluations/routing/results/{name}.tsv"),
                ]
                if name == "challenge":
                    command.append("--challenge")
                lines = subprocess.check_output(command, text=True).splitlines()
                self.assertIn(total, lines)

    def test_preserve_and_remove(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / ".codex/AGENTS.md"
            path.parent.mkdir()
            original = "Personal instructions\n"
            path.write_text(original)
            cmd = [sys.executable, str(INSTALL), "--host", "all", "--home", tmp]

            def install(*args):
                return subprocess.check_output(cmd + list(args), text=True)

            self.assertIn("Changes: 4", install("--dry-run"))
            self.assertEqual(path.read_text(), original)
            self.assertIn("Changes: 4", install())
            self.assertIn("Changes: 0", install())
            self.assertTrue(path.read_text().startswith(original))
            self.assertIn("Changes: 4", install("--remove"))
            self.assertEqual(path.read_text(), original)
            self.assertFalse((Path(tmp) / ".claude/CLAUDE.md").exists())
            path.write_text("<!-- engineering-skills:routing -->\n")
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertFalse((Path(tmp) / ".omp/agent/AGENTS.md").exists())
