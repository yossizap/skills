#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Offline Zoekt index, freshness, and bounded search for a local Git tree."""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORE = Path(os.environ.get("CODE_SEARCH_STORE", ROOT / ".local/code-search-tools"))
NAME = re.compile(r"[A-Za-z0-9_.-]+\Z")


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def sha(path):
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def shard_record(path):
    info = path.stat()
    return {"size": info.st_size, "mtime_ns": info.st_mtime_ns, "sha256": sha(path)}


def locate(name):
    if name in (".", "..") or not NAME.fullmatch(name):
        raise ValueError(
            "index name must use letters, digits, period, underscore, or dash"
        )
    return STORE / "indexes" / "zoekt" / name


def state(repo):
    repo = repo.resolve(strict=True)
    return {
        "repo": str(repo),
        "commit": git(repo, "rev-parse", "HEAD"),
        "dirty": bool(git(repo, "status", "--porcelain", "--untracked-files=all")),
    }


def check(name, deep=True):
    folder = locate(name)
    metadata = json.loads((folder / ".source.json").read_text())
    current = state(Path(metadata["repo"]))
    if current != {key: metadata[key] for key in ("repo", "commit", "dirty")}:
        raise ValueError(f"stale index {name}: source revision or dirty state changed")
    if current["dirty"]:
        raise ValueError(
            f"index {name} covers committed content only; worktree is dirty"
        )
    shards = sorted(folder.glob("*.zoekt"))
    if not shards:
        raise ValueError(f"index {name} has no Zoekt shards")
    recorded = metadata["shards"]
    observed = {path.name for path in shards}
    if observed != set(recorded):
        raise ValueError(f"index {name} shard set differs from manifest")
    for path in shards:
        info = path.stat()
        prior = recorded[path.name]
        if (info.st_size, info.st_mtime_ns) != (prior["size"], prior["mtime_ns"]):
            raise ValueError(f"index {name} shard metadata differs from manifest")
        if deep and sha(path) != prior["sha256"]:
            raise ValueError(f"index {name} shard hashes differ from manifest")
    if sha(STORE / "bin/zoekt-git-index") != metadata["indexer_sha256"]:
        raise ValueError(f"index {name} indexer differs from manifest")
    return metadata


def index(name, repo):
    snapshot = state(repo)
    if snapshot["dirty"]:
        raise ValueError("Zoekt Git indexing covers commits; clean the worktree first")
    folder = locate(name)
    folder.mkdir(parents=True, exist_ok=True)
    old = folder / ".source.json"
    if old.exists() and json.loads(old.read_text())["repo"] != snapshot["repo"]:
        raise ValueError(f"index {name} is already assigned to another repository")
    binary = STORE / "bin/zoekt-git-index"
    subprocess.run(
        [str(binary), "-index", str(folder), "-incremental", snapshot["repo"]],
        check=True,
    )
    shards = sorted(folder.glob("*.zoekt"))
    if not shards:
        raise ValueError("Zoekt wrote no shards")
    snapshot["indexer_sha256"] = sha(binary)
    snapshot["shards"] = {path.name: shard_record(path) for path in shards}
    (folder / ".source.json").write_text(json.dumps(snapshot, indent=2) + "\n")
    check(name)
    print(json.dumps(snapshot))


def search(name, pattern, limit):
    metadata = check(name, deep=False)
    command = [str(STORE / "bin/zoekt"), "-index_dir", str(locate(name)), "--", pattern]
    process = subprocess.Popen(
        command, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True
    )
    count = 0
    truncated = False
    try:
        for line in process.stdout:
            if count >= limit:
                truncated = True
                process.terminate()
                break
            line = line.rstrip("\n")
            if len(line) > 500:
                line = line[:500] + "...[line truncated]"
            print(line)
            count += 1
        process.wait(timeout=10)
        if process.returncode not in (0, -15):
            raise RuntimeError(f"Zoekt query exited {process.returncode}")
    finally:
        if process.poll() is None:
            process.kill()
            process.wait()
    label = " (result limit reached)" if truncated else ""
    print(
        f"# {count} displayed lines{label}; source {metadata['commit']}",
        file=sys.stderr,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("index", help="refresh a clean local Git worktree")
    add.add_argument("name")
    add.add_argument("repo", type=Path)
    status = commands.add_parser("status", help="verify source and shard freshness")
    status.add_argument("name")
    query = commands.add_parser("query", help="bounded source search")
    query.add_argument("name")
    query.add_argument("pattern")
    query.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()
    if args.command == "index":
        index(args.name, args.repo)
    elif args.command == "status":
        print(json.dumps(check(args.name)))
    else:
        if not 1 <= args.limit <= 200:
            parser.error("--limit must be 1..200")
        search(args.name, args.pattern, args.limit)


if __name__ == "__main__":
    main()
