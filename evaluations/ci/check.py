# SPDX-License-Identifier: Apache-2.0
"""Check published paths and install every host in a temporary home."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]


def audit():
    bad = re.compile(
        rb"/(?:home|Users)/[\w.-]+/|/mnt/benchmark[s]/|-----BEGIN (?:OPENSSH |RSA |EC )?PRIVATE KEY-----|gh[pousr]_[\w]{36,}|github_pat_[\w]{40,}|https?://[^/\s:@]+:[^/\s@]+@"
    )
    issues = []
    for name in (
        subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
        .decode()
        .split("\0")
    ):
        if not name:
            continue
        path = ROOT / name
        if path.is_symlink():
            if not path.exists() or ROOT not in path.resolve().parents:
                issues.append(name)
            continue
        if path.name in {".env", "auth.json", "id_rsa", "id_ed25519"} or bad.search(
            path.read_bytes()
        ):
            issues.append(name)
    for doc in [
        ROOT / "README.md",
        *(ROOT / "docs").glob("*.md"),
        *(ROOT / "evaluations").glob("*/README.md"),
    ]:
        for link in re.findall(r"\]\(([^ )]+)\)", doc.read_text()):
            if ":" not in link and not (doc.parent / link.split("#")[0]).exists():
                issues.append(f"{doc.name} -> {link}")
    if issues:
        raise SystemExit("Review paths or sensitive material in " + ", ".join(issues))


def install(base, home):
    env = dict(os.environ, HOME=str(home))
    for k in (
        "CODEX_HOME",
        "PI_CODING_AGENT_DIR",
        "CLAUDE_CONFIG_DIR",
        "XDG_CONFIG_HOME",
    ):
        env.pop(k, None)

    def run(script, *args):
        return subprocess.check_output(
            [
                sys.executable,
                str(base / "scripts" / script),
                "--host",
                "all",
                "--home",
                str(home),
                *args,
            ],
            text=True,
            env=env,
        )

    run("install.py", "--profiles")
    rows = json.loads(run("install.py", "--profiles", "--dry-run", "--json"))
    names = {
        s["name"]
        for s in json.loads((base / "skills-manifest.json").read_text())["skills"]
    }
    for host in ("codex", "opencode", "omp", "claude"):
        expected = names if host == "claude" else names - {"spec-to-code-compliance"}
        got = {r["name"] for r in rows if r["host"] == host and r["kind"] == "skill"}
        if got != expected:
            raise SystemExit(f"{host} inventory mismatch {got^expected}")
        print(f"- {host} installed {len(got)} skill directories")
    for row in rows:
        target = Path(row["destination"])
        if row["kind"] == "skill":
            target = target / "SKILL.md"
        if row["action"] != "unchanged" or not target.is_file():
            raise SystemExit(f"Broken or unstable installation of {row['name']}")
    run("install-routing.py")
    if "Changes: 0" not in run("install-routing.py", "--dry-run"):
        raise SystemExit("Repeated routing changed instructions")


if __name__ == "__main__":
    if len(sys.argv) == 3:
        install(Path(sys.argv[1]), Path(sys.argv[2]))
    else:
        audit()
        with tempfile.TemporaryDirectory() as tmp:
            install(ROOT, Path(tmp))
