"""Manage only the marked routing paragraph in each host's user instructions."""

import argparse
from datetime import datetime, timezone
import os
from pathlib import Path
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- engineering-skills:routing -->"
END = "<!-- /engineering-skills:routing -->"


def update(text, guidance, remove):
    if START in text or END in text:
        if (
            text.count(START) != 1
            or text.count(END) != 1
            or text.index(END) < text.index(START)
        ):
            raise ValueError("Ambiguous routing markers. No instructions changed.")
        before, rest = text.split(START)
        after = rest.split(END)[1]
        if remove:
            return before + (after[1:] if after.startswith("\n") else after)
    elif remove:
        return text
    else:
        before = text + ("\n" if text and not text.endswith("\n") else "")
        after = "\n"
    return before + START + "\n" + guidance.strip() + "\n" + END + after


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home", type=Path)
    parser.add_argument(
        "--host", choices=["all", "codex", "claude", "omp", "opencode"], required=True
    )
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--remove", action="store_true")
    args = parser.parse_args()
    home = args.home or Path.home()
    env = {} if args.home else os.environ
    paths = {
        "codex": Path(env.get("CODEX_HOME", home / ".codex")) / "AGENTS.md",
        "claude": Path(env.get("CLAUDE_CONFIG_DIR", home / ".claude")) / "CLAUDE.md",
        "omp": Path(env.get("PI_CODING_AGENT_DIR", home / ".omp/agent")) / "AGENTS.md",
        "opencode": Path(env.get("XDG_CONFIG_HOME", home / ".config"))
        / "opencode/AGENTS.md",
    }
    guidance = (ROOT / "profiles/shared/routing.md").read_text()
    backup = (
        home
        / ".local/state/engineering-skills/routing"
        / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    )
    changes = []
    for host, path in paths.items():
        if args.host not in ("all", host):
            continue
        if path.is_symlink():
            raise ValueError(f"Manage the symlink source separately: {path}")
        original = path.read_bytes().decode() if path.exists() else ""
        new = update(original, guidance, args.remove)
        if original != new:
            changes.append((host, path, new))
    for host, path, new in changes:
        print("Would update" if args.dry_run else "Updating", path)
        if args.dry_run:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            backup.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, backup / (host + ".md"))
        if not new:
            path.unlink()
            continue
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
            f.write(new.encode())
        if path.exists():
            shutil.copymode(path, f.name)
        os.replace(f.name, path)
    print("Changes:", len(changes))
    if backup.exists():
        print("Backups:", backup)


if __name__ == "__main__":
    main()
