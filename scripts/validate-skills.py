#!/usr/bin/env python3
"""Validate plugin packaging, skill identities and relative documentation links."""
import argparse
import json
import re
import shutil
import subprocess
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--skills-ref", action="store_true", help="also run an installed official skills-ref validator")
parser.add_argument("--skills-ref-bin", default="skills-ref", help="path to the local skills-ref executable")
args = parser.parse_args()

root = Path(__file__).resolve().parents[1]
catalog = json.loads((root / "skills-manifest.json").read_text())
marketplace = json.loads((root / ".claude-plugin/marketplace.json").read_text())
names = set()
plugin_names = set()
for plugin in marketplace["plugins"]:
    assert plugin["name"] not in plugin_names, plugin["name"]
    plugin_names.add(plugin["name"])
    directory = root / plugin["source"]
    metadata = json.loads((directory / ".claude-plugin/plugin.json").read_text())
    assert metadata["name"] == plugin["name"], directory
    assert metadata["description"] == plugin["description"], directory
    assert metadata["version"] == plugin["version"], directory
    assert (directory / "README.md").is_file(), directory
for entry in catalog["skills"]:
    name = entry["name"]
    assert name not in names, name
    names.add(name)
    assert entry["plugin"] in plugin_names, entry
    assert entry["path"] == f"plugins/{entry['plugin']}/skills/{name}", entry
    directory = root / entry["path"]
    bundle_readme = directory.parents[1] / "README.md"
    assert f"(skills/{name}/SKILL.md)" in bundle_readme.read_text(), (bundle_readme, name)
    assert (directory / "SOURCE.md").is_file(), name
    content = (directory / "SKILL.md").read_text()
    assert re.search(rf"""^name: ['"]?{re.escape(name)}['"]?\s*$""", content, re.MULTILINE), name
    assert re.search(r"^description:", content, re.MULTILINE), name
    assert (root / "skills" / name).resolve() == directory.resolve(), name
    for document in directory.rglob("*.md"):
        if any(part in {"node_modules", ".venv", ".git"} for part in document.parts):
            continue
        prose = re.sub(r"(?ms)^\s*```.*?^\s*```[^\n]*", "", document.read_text())
        prose = re.sub(r"`[^`\n]*`", "", prose)
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", prose):
            if "://" in target or target.startswith(("#", "/")):
                continue
            path = target.split("#", 1)[0]
            assert (document.parent / path).exists(), (document, target)
catalog_text = (root / "CATALOG.md").read_text()
assert re.search(rf"^{len(names)} skills in {len(plugin_names)} bundles\.", catalog_text, re.MULTILINE), "CATALOG.md count"
listed = re.findall(r"\[([a-z0-9-]+)\]\((plugins/[a-z0-9-]+/skills/[a-z0-9-]+/SKILL\.md)\)", catalog_text)
expected = {(entry["name"], f"{entry['path']}/SKILL.md") for entry in catalog["skills"]}
assert len(listed) == len(expected) and set(listed) == expected, "CATALOG.md skill links differ from manifest"
print(f"Validated {len(marketplace['plugins'])} plugins and {len(names)} skills")
if args.skills_ref:
    executable = shutil.which(args.skills_ref_bin)
    if executable is None:
        parser.error(f"skills-ref executable not found: {args.skills_ref_bin}")
    failures = []
    for entry in catalog["skills"]:
        directory = root / entry["path"]
        result = subprocess.run([executable, "validate", str(directory)], capture_output=True, text=True)
        if result.returncode:
            failures.append((entry["name"], result.returncode, (result.stdout + result.stderr).strip()))
    if failures:
        for name, code, output in failures:
            print(f"skills-ref: {name}: exit {code}: {output}")
        raise SystemExit(f"skills-ref rejected {len(failures)} of {len(names)} skills")
    print(f"skills-ref validated {len(names)} skills")
