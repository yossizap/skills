#!/usr/bin/env python3
"""Inventory shallow Git roots without traversing their source trees."""

import argparse
import json
import os
from collections import deque
from pathlib import Path


SKIP = {
    ".git", ".cache", ".venv", "venv", "node_modules", "__pycache__",
    "build", "dist", "target", "out", "tmp", "scratch", "downloads",
    "sstate-cache", "vendor", "third_party", "external", "lost+found",
    ".Trash-1000", ".Trash", ".Trash-0",
}
ENTRYPOINTS = (
    "AGENTS.md", "CLAUDE.md", "README.md", "CONTRIBUTING.md",
    "docs/README.md", "tests/README.md", "pyproject.toml", "CMakeLists.txt",
    "CMakePresets.json", "Cargo.toml", "package.json", "Makefile", "justfile",
)
CONFIG_MARKERS = (".mcp.json", ".codex/config.toml", ".claude/settings.json")


def nonnegative(value):
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError("must be nonnegative")
    return number


def inventory(roots, max_depth=1, max_dirs=2000):
    queue = deque((Path(p).expanduser().absolute(), 0) for p in roots)
    seen = set()
    repositories, errors, aliases = [], [], []
    visited = 0
    while queue and visited < max_dirs:
        path, depth = queue.popleft()
        try:
            canonical = path.resolve(strict=True)
            if canonical in seen:
                aliases.append({"path": str(path), "canonical_path": str(canonical)})
                continue
            seen.add(canonical)
            visited += 1
            entries = {entry.name: entry for entry in os.scandir(path)}
            marker = entries.get(".git")
            if marker is not None:
                if marker.is_symlink():
                    errors.append({"path": str(path), "error": "symlinked .git marker not followed"})
                    continue
                if not marker.is_dir(follow_symlinks=False) and not marker.is_file(follow_symlinks=False):
                    errors.append({"path": str(path), "error": "unsupported .git marker type"})
                    continue
                skills = []
                for relative in (".agents/skills", ".codex/skills", ".claude/skills", "skills"):
                    folder = path / relative
                    if folder.is_symlink() or not folder.is_dir():
                        continue
                    for entry in sorted(folder.iterdir()):
                        if not entry.is_symlink() and entry.is_dir() and (entry / "SKILL.md").is_file():
                            skills.append(str(entry.relative_to(path) / "SKILL.md"))
                repositories.append({
                    "path": str(path), "canonical_path": str(canonical),
                    "git_marker": "directory" if marker.is_dir(follow_symlinks=False) else "file",
                    "entrypoints": [name for name in ENTRYPOINTS if (path / name).is_file()],
                    "skill_entrypoints": skills,
                    "config_markers": [name for name in CONFIG_MARKERS if (path / name).is_file()],
                })
                continue
            if depth >= max_depth:
                continue
            for name, entry in sorted(entries.items()):
                if name.startswith(".") or name in SKIP or name.startswith("build-"):
                    continue
                if entry.is_dir(follow_symlinks=False) and not entry.is_symlink():
                    queue.append((Path(entry.path), depth + 1))
        except OSError as error:
            errors.append({"path": str(path), "error": str(error)})
    return {
        "schema_version": 1,
        "scope": {"roots": list(roots), "max_depth": max_depth, "max_dirs": max_dirs,
                  "follow_child_symlinks": False, "stop_at_repository": True},
        "directories_visited": visited, "truncated": bool(queue),
        "repositories": sorted(repositories, key=lambda item: item["path"]),
        "aliases": aliases, "errors": errors,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", nargs="+")
    parser.add_argument("--max-depth", type=nonnegative, default=1,
                        help="directory levels below each supplied root (default: 1)")
    parser.add_argument("--max-dirs", type=nonnegative, default=2000,
                        help="total directory visit budget (default: 2000)")
    args = parser.parse_args()
    result = inventory(args.roots, args.max_depth, args.max_dirs)
    print(json.dumps(result, indent=2))
    return 2 if result["errors"] or result["truncated"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
