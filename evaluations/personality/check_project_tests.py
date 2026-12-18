# SPDX-License-Identifier: Apache-2.0
"""Run each maintenance trial's own checks in disposable offline Docker."""

import argparse
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / ".local/personality-maintenance"
IMAGE = "skills-handoff:offline"
RUNNER = r"""
import os, shutil, subprocess, sys
from pathlib import Path

name = sys.argv[1]
source = Path('/source')
work = Path('/work/project')
shutil.copytree(source, work, ignore=shutil.ignore_patterns(
    '.git', '.venv', '__pycache__', '.pytest_cache', '*.egg-info',
    'build', 'dist', 'install', 'consumer-build'))
commands = {
    'queue': [['python', 'scripts/check.py']],
    'cli': [['python', '-m', 'unittest', 'discover', '-s', 'tests', '-v']],
    'library': [['cmake', '-S', '.', '-B', 'build', '-DBUILD_TESTING=ON'],
                ['cmake', '--build', 'build'],
                ['ctest', '--test-dir', 'build', '--output-on-failure']],
}[name]
env = dict(os.environ, HOME='/tmp', PYTHONPATH=str(work / 'src'), PIP_NO_INDEX='1')
for command in commands:
    print('+ ' + ' '.join(command), flush=True)
    result = subprocess.run(command, cwd=work, env=env, timeout=90)
    if result.returncode:
        raise SystemExit(result.returncode)
"""


def run(raw, name, arm):
    source = raw / f"{name}-role-{arm}/out"
    if not source.is_dir():
        raise FileNotFoundError(source)
    command = [
        "docker",
        "run",
        "--rm",
        "--network",
        "none",
        "--cap-drop",
        "ALL",
        "--security-opt",
        "no-new-privileges",
        "--read-only",
        "--tmpfs",
        "/tmp:rw,exec,nosuid,nodev,size=256m",
        "--tmpfs",
        "/work:rw,exec,nosuid,nodev,size=512m",
        "--memory",
        "1g",
        "--pids-limit",
        "128",
        "--user",
        f"{os.getuid()}:{os.getgid()}",
        "-v",
        f"{source.resolve()}:/source:ro",
        IMAGE,
        "timeout",
        "180",
        "python",
        "-c",
        RUNNER,
        name,
    ]
    return subprocess.run(command, capture_output=True, text=True, timeout=200)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--raw", type=Path, default=SOURCE, help="private maintenance trial directory"
    )
    args = parser.parse_args()
    failed = False
    for name in ("queue", "cli", "library"):
        for arm in ("skills", "combined"):
            result = run(args.raw, name, arm)
            print(f"{name}/{arm}: exit {result.returncode}")
            print(result.stdout, end="")
            print(result.stderr, end="")
            failed |= result.returncode != 0
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
