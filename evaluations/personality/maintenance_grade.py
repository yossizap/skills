# SPDX-License-Identifier: Apache-2.0
"""Grade maintenance candidates only inside disposable offline containers."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKS = ROOT / "evaluations/handoff"
IMAGE = "skills-handoff:offline"
NAMES = {"queue", "library", "cli"}
sys.path.insert(0, str(ROOT))
from evaluations.ci import repository  # noqa: E402


class InfrastructureError(RuntimeError):
    """The grading environment failed, so candidate quality is unknown."""


def preflight():
    """Require the local Docker daemon and the offline grading image."""
    try:
        check = subprocess.run(
            ["docker", "image", "inspect", IMAGE],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            timeout=15,
            text=True,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise InfrastructureError("Docker preflight failed") from exc
    if check.returncode:
        raise InfrastructureError(
            "Offline grading image or Docker daemon is unavailable"
        )
    try:
        probe = subprocess.run(
            [
                "docker",
                "run",
                "--rm",
                "--network",
                "none",
                "--cap-drop",
                "ALL",
                "--read-only",
                "--tmpfs",
                "/tmp:rw,nosuid,nodev,size=32m",
                "-v",
                f"{CHECKS}:/checks:ro",
                "-w",
                "/checks",
                IMAGE,
                "python",
                "-c",
                "import grade, grade_maintenance",
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            timeout=30,
            text=True,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise InfrastructureError("Maintenance grader preflight failed") from exc
    if probe.returncode:
        raise InfrastructureError("Maintenance grader dependencies are unavailable")


def _new_grade(project, name):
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
        "/tmp:rw,exec,nosuid,nodev,size=512m",
        "--memory",
        "1g",
        "--pids-limit",
        "128",
        "--user",
        f"{os.getuid()}:{os.getgid()}",
        "-e",
        "HOME=/tmp",
        "-e",
        "PIP_NO_INDEX=1",
        "-v",
        f"{project}:/candidate:ro",
        "-v",
        f"{CHECKS}:/checks:ro",
        "-w",
        "/checks",
        IMAGE,
        "timeout",
        "150",
        "python",
        "-c",
        "from pathlib import Path; from grade_maintenance import check; check(Path('/candidate'), '"
        + name
        + "')",
    ]
    try:
        result = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=175,
            text=True,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise InfrastructureError("Maintenance grader could not complete") from exc
    if result.returncode == 0:
        return True
    if result.returncode == 1 and "Traceback (most recent call last):" in result.stderr:
        return False
    raise InfrastructureError(
        f"Maintenance grader exited {result.returncode}: {result.stderr[-300:]}"
    )


def grade(project, name):
    """Return independent old-create and new-maintenance pass flags."""
    if name not in NAMES:
        raise ValueError(f"unknown maintenance case: {name}")
    project = Path(project).resolve(strict=False)
    try:
        old = repository.grade(project, "create", name)
    except (OSError, subprocess.TimeoutExpired, RuntimeError) as exc:
        raise InfrastructureError("Old-behavior grader could not complete") from exc
    new = _new_grade(project, name)
    if new and not old:
        raise InfrastructureError("Maintenance grader passed while old behavior failed")
    return {"old": old, "new": new}
