from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
PACKAGER = REPO_ROOT / "scripts" / "prepare_skillhub_package.py"
WORKFLOW = REPO_ROOT / ".github" / "workflows" / "publish-skillhub.yml"

EXPECTED_FILES = {
    "README.md",
    "SKILL.md",
    "agents/openai.yaml",
    "package-lock.json",
    "package.json",
    "references/compatibility.md",
    "scripts/convert_drawio_to_vsdx.sh",
    "scripts/export_vsdx.js",
    "scripts/validate_vsdx.py",
}


class SkillHubPackageTests(unittest.TestCase):
    def test_builds_exact_versioned_publish_package_without_mutating_source(self) -> None:
        source_skill_before = (REPO_ROOT / "SKILL.md").read_bytes()
        package_version = json.loads(
            (REPO_ROOT / "package.json").read_text(encoding="utf-8")
        )["version"]

        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "skillhub-package"
            result = subprocess.run(
                [sys.executable, str(PACKAGER), str(output)],
                cwd=REPO_ROOT,
                capture_output=True,
                text=True,
                check=False,
            )

            self.assertEqual(result.returncode, 0, msg=result.stderr)
            actual_files = {
                path.relative_to(output).as_posix()
                for path in output.rglob("*")
                if path.is_file()
            }
            self.assertEqual(actual_files, EXPECTED_FILES)

            skill_text = (output / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("slug: drawio-to-visio", skill_text)
            self.assertIn("displayName: drawio-to-visio", skill_text)
            self.assertIn(f"version: {package_version}", skill_text)
            self.assertIn("license: Apache-2.0", skill_text)
            self.assertIn("summary:", skill_text)

        self.assertEqual((REPO_ROOT / "SKILL.md").read_bytes(), source_skill_before)

    def test_package_and_lock_versions_match(self) -> None:
        package = json.loads((REPO_ROOT / "package.json").read_text(encoding="utf-8"))
        package_lock = json.loads(
            (REPO_ROOT / "package-lock.json").read_text(encoding="utf-8")
        )

        self.assertEqual(package_lock["version"], package["version"])
        self.assertEqual(package_lock["packages"][""]["version"], package["version"])

    def test_refuses_to_merge_into_a_nonempty_output_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "skillhub-package"
            output.mkdir()
            (output / "unrelated.txt").write_text("keep", encoding="utf-8")

            result = subprocess.run(
                [sys.executable, str(PACKAGER), str(output)],
                cwd=REPO_ROOT,
                capture_output=True,
                text=True,
                check=False,
            )

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("output directory is not empty", result.stderr)
            self.assertEqual((output / "unrelated.txt").read_text(), "keep")

    def test_workflow_is_version_gated_and_does_not_put_token_on_command_line(self) -> None:
        workflow = WORKFLOW.read_text(encoding="utf-8")

        self.assertIn("- package.json", workflow)
        self.assertIn("default: false", workflow)
        self.assertIn("fetch-depth: 0", workflow)
        self.assertIn("current_version=", workflow)
        self.assertIn("previous_version=", workflow)
        self.assertIn("release version must increase", workflow)
        self.assertIn("steps.release.outputs.publish == 'true'", workflow)
        self.assertIn("--kit-version 2026.8.5", workflow)
        self.assertIn(
            "3bbe2ba15ada2eb7a94a2b760fead83be5f4164ab28a6c8b0944dbc539f7e236",
            workflow,
        )
        self.assertIn("skillhub-cli-2026.8.5.tar.gz", workflow)
        self.assertIn("playwright install --with-deps chromium", workflow)
        self.assertIn("bash scripts/convert_drawio_to_vsdx.sh", workflow)
        self.assertIn('tests/fixtures/minimal.drawio', workflow)
        self.assertIn('CI conversion marker', workflow)
        self.assertIn("SKILLHUB_TOKEN: ${{ secrets.SKILLHUB_TOKEN }}", workflow)
        self.assertNotIn("--token", workflow)
        self.assertLess(workflow.index("Run unit tests"), workflow.index("Publish SkillHub version"))
        self.assertLess(
            workflow.index("Run real conversion smoke test"),
            workflow.index("Publish SkillHub version"),
        )


if __name__ == "__main__":
    unittest.main()
