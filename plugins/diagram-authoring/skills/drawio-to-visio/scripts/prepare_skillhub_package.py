#!/usr/bin/env python3
"""Build the minimal SkillHub release package without changing source metadata."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path


RELEASE_FILES = (
    "README.md",
    "SKILL.md",
    "agents/openai.yaml",
    "package-lock.json",
    "package.json",
    "references/compatibility.md",
    "scripts/convert_drawio_to_vsdx.sh",
    "scripts/export_vsdx.js",
    "scripts/validate_vsdx.py",
)
SKILLHUB_METADATA = {
    "slug": "drawio-to-visio",
    "displayName": "drawio-to-visio",
    "summary": (
        "Convert Draw.io diagrams to editable Visio VSDX locally, with strict "
        "OPC and page-content validation."
    ),
    "license": "Apache-2.0",
}
SEMVER = re.compile(r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$")


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def release_version(source_root: Path) -> str:
    try:
        package = json.loads((source_root / "package.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"cannot read package.json: {exc}")
    version = str(package.get("version", "")).strip()
    if not SEMVER.fullmatch(version):
        fail(f"package.json has an invalid release version: {version!r}")
    return version


def add_skillhub_metadata(skill_text: str, version: str) -> str:
    if not skill_text.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")
    closing = skill_text.find("\n---\n", 4)
    if closing < 0:
        fail("SKILL.md frontmatter is not closed")

    metadata_keys = {*SKILLHUB_METADATA, "version"}
    source_lines = skill_text[4:closing].splitlines()
    retained = [
        line
        for line in source_lines
        if line.split(":", 1)[0].strip() not in metadata_keys
    ]
    additions = [
        f"slug: {SKILLHUB_METADATA['slug']}",
        f"displayName: {SKILLHUB_METADATA['displayName']}",
        f"version: {version}",
        f"summary: {json.dumps(SKILLHUB_METADATA['summary'], ensure_ascii=False)}",
        f"license: {SKILLHUB_METADATA['license']}",
    ]
    frontmatter = "\n".join([*retained, *additions])
    return f"---\n{frontmatter}{skill_text[closing:]}"


def build_package(source_root: Path, output: Path) -> dict[str, object]:
    if output.exists() and any(output.iterdir()):
        fail(f"output directory is not empty: {output}")
    output.mkdir(parents=True, exist_ok=True)

    version = release_version(source_root)
    for relative_name in RELEASE_FILES:
        source = source_root / relative_name
        if not source.is_file() or source.is_symlink():
            fail(f"required regular file is missing: {relative_name}")
        destination = output / relative_name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)

    skill_path = output / "SKILL.md"
    skill_path.write_text(
        add_skillhub_metadata(skill_path.read_text(encoding="utf-8"), version),
        encoding="utf-8",
    )
    return {
        "slug": SKILLHUB_METADATA["slug"],
        "version": version,
        "fileCount": len(RELEASE_FILES),
        "output": str(output.resolve()),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument(
        "--source-root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
    )
    args = parser.parse_args()
    result = build_package(args.source_root.resolve(), args.output.resolve())
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
