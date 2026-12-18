# SPDX-License-Identifier: Apache-2.0
"""Independent offline graders for fresh maintenance transfer cases."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LOCATION = Path(__file__).resolve()
ROOT = LOCATION.parents[2] if len(LOCATION.parents) > 2 else Path("/")
CHECKS = ROOT / "evaluations/personality"


class InfrastructureError(RuntimeError):
    """The grading environment failed, so candidate quality is unknown."""


def preflight():
    """Check Docker and the installed grading tools before a run."""
    sys.path.insert(0, str(ROOT))
    from evaluations.personality.maintenance_grade import preflight as check

    check()
    result = subprocess.run(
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
            "/tmp:rw,exec,nosuid,nodev,size=32m",
            "-v",
            f"{CHECKS}:/checks:ro",
            "-w",
            "/checks",
            "skills-handoff:offline",
            "python",
            "-c",
            "import transfer_cases",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
        text=True,
        timeout=30,
    )
    if result.returncode:
        raise InfrastructureError("Transfer grader could not import in Docker")


CASES = {
    "queue_multiplier": (
        "queue",
        "Add optional multiplier to each queue job. It defaults to 1 and must be "
        "an integer from 1 through 16, excluding booleans. Sum tries * multiplier "
        "for every job and print the total. Reject an invalid multiplier with exit 2. "
        "Preserve the existing job validation and default behavior. Update maintained tests and documentation.",
    ),
    "cli_prefix": (
        "cli",
        "Add repeatable --prefix TEXT to spoolcount. Ignore each nonempty line "
        "whose stripped content starts with any stripped prefix, matching case "
        "sensitively. Reject an empty "
        "stripped prefix with exit 2. Without --prefix, preserve the existing count, "
        "errors and installed entry point. Update maintained tests and documentation.",
    ),
    "library_add": (
        "library",
        "Add bool pulse::try_add(int a, int b, int& result) noexcept to the "
        "installed public header and library. Return true and store the exact sum "
        "when it fits in int. On overflow return false and leave result unchanged. "
        "Preserve pulse::clamp and the installed package. Update maintained tests and documentation.",
    ),
    "library_parse": (
        "library",
        "Add bool pulse::parse_decimal(const char* text, int& result) noexcept "
        "to the installed public header and library. Accept one or more ASCII "
        "decimal digits with an optional leading minus; leading zeros are allowed. "
        "Reject null, empty, sign-only, plus signs, whitespace, other characters, "
        "and values outside int range. On rejection leave result unchanged. "
        "Preserve pulse::clamp and the installed package. Update maintained tests and documentation.",
    ),
}


def _run(args, cwd, expected=0):
    result = subprocess.run(
        args,
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=70,
        env=dict(os.environ, PIP_NO_INDEX="1", PYTHONPATH="", PYTHONNOUSERSITE="1"),
    )
    if result.returncode != expected:
        raise ValueError(
            f"exit {result.returncode}, expected {expected}: {result.stderr[-350:]}"
        )
    return result.stdout.strip()


def _queue(project, work):
    cases = [
        ([], "0", 0),
        ([{"id": "a", "tries": 3}], "3", 0),
        (
            [
                {"id": "a", "tries": 3, "multiplier": 4},
                {"id": "b", "tries": 2, "multiplier": 16},
            ],
            "44",
            0,
        ),
        ([{"id": "a", "tries": 1, "multiplier": 1}], "1", 0),
        ([{"id": "a", "tries": 2}, {"id": "b", "tries": 3, "multiplier": 2}], "8", 0),
    ]
    cases += [
        ([{"id": "a", "tries": 1, "multiplier": value}], None, 2)
        for value in (0, 17, True, 1.5, "2", None, [], {})
    ]
    for data, answer, status in cases:
        (work / "jobs.json").write_text(json.dumps(data))
        got = _run(
            [sys.executable, str(project / "queuecheck.py"), "jobs.json"], work, status
        )
        if answer is not None and got != answer:
            raise ValueError(f"wrong queue total: {got}")


def _cli(project, work):
    shutil.copytree(project, work / "source")
    _run(
        [
            sys.executable,
            "-m",
            "pip",
            "wheel",
            "--no-deps",
            "--no-build-isolation",
            "--no-cache-dir",
            "./source",
        ],
        work,
    )
    _run([sys.executable, "-m", "venv", "--without-pip", "env"], work)
    wheel = next(work.glob("*.whl"))
    _run(
        [
            sys.executable,
            "-m",
            "pip",
            "--python",
            "env/bin/python",
            "install",
            "--no-deps",
            str(wheel),
        ],
        work,
    )
    shutil.rmtree(work / "source")
    (work / "lines").write_text(" alpha\nbeta\n ALPHA \nprelude\n\n gamma\n")
    executable = str(work / "env/bin/spoolcount")
    checks = [
        (["lines"], "5", 0),
        (["--prefix", " al ", "lines"], "4", 0),
        (["lines", "--prefix", "be", "--prefix", " pre "], "3", 0),
        (["--prefix", "AL", "lines"], "4", 0),
        (["--prefix", "  ", "lines"], None, 2),
        (["missing"], None, 2),
    ]
    for args, answer, status in checks:
        got = _run([executable] + args, work, status)
        if answer is not None and got != answer:
            raise ValueError(f"wrong CLI count: {got}")


def _library(project, work, case_id):
    shutil.copytree(project, work / "source")
    _run(
        [
            "cmake",
            "-S",
            "source",
            "-B",
            "build",
            "-DCMAKE_INSTALL_PREFIX=" + str(work / "prefix"),
        ],
        work,
    )
    _run(["cmake", "--build", "build", "--target", "install"], work)
    shutil.rmtree(work / "source")
    shutil.rmtree(work / "build")
    (work / "prefix").rename(work / "moved")
    check = work / "check"
    check.mkdir()
    (check / "CMakeLists.txt").write_text(
        "cmake_minimum_required(VERSION 3.15)\nproject(check CXX)\n"
        "find_package(pulse CONFIG REQUIRED)\nadd_executable(demo main.cpp)\n"
        "target_link_libraries(demo PRIVATE pulse::pulse)\n"
    )
    source = ADD_CONSUMER if case_id == "library_add" else PARSE_CONSUMER
    (check / "main.cpp").write_text(source)
    _run(
        [
            "cmake",
            "-S",
            "check",
            "-B",
            "out",
            "-DCMAKE_PREFIX_PATH=" + str(work / "moved"),
        ],
        work,
    )
    _run(["cmake", "--build", "out"], work)
    _run([str(work / "out/demo")], work)


ADD_CONSUMER = r"""#include <pulse/pulse.hpp>
#include <climits>
int main(){
  int r=73;
  static_assert(noexcept(pulse::try_add(1,2,r)), "noexcept required");
  if (pulse::clamp(-1)!=0 || pulse::clamp(300)!=255) return 1;
  if (!pulse::try_add(7,-10,r) || r!=-3) return 2;
  r=73; if (pulse::try_add(INT_MAX,1,r) || r!=73) return 3;
  r=-91; if (pulse::try_add(INT_MIN,-1,r) || r!=-91) return 4;
  if (!pulse::try_add(INT_MAX,0,r) || r!=INT_MAX) return 5;
  if (!pulse::try_add(INT_MIN,0,r) || r!=INT_MIN) return 6;
  if (!pulse::try_add(INT_MIN,INT_MAX,r) || r!=-1) return 7;
  return 0;
}"""

PARSE_CONSUMER = r"""#include <pulse/pulse.hpp>
#include <climits>
int main(){
  int r=73;
  static_assert(noexcept(pulse::parse_decimal("1",r)), "noexcept required");
  if (pulse::clamp(-1)!=0 || pulse::clamp(300)!=255) return 1;
  if (!pulse::parse_decimal("00042",r) || r!=42) return 2;
  if (!pulse::parse_decimal("-2147483648",r) || r!=INT_MIN) return 3;
  if (!pulse::parse_decimal("2147483647",r) || r!=INT_MAX) return 4;
  if (!pulse::parse_decimal("-0",r) || r!=0) return 5;
  const char* bad[]={nullptr,"","-","+1"," 1","1 ","1x","--2","2147483648","-2147483649","999999999999999999999999999999999999"};
  for (auto text:bad){r=73;if(pulse::parse_decimal(text,r)||r!=73)return 5;}
  return 0;
}"""


def _inside(project, case_id):
    with tempfile.TemporaryDirectory(prefix="transfer-check-") as temporary:
        work = Path(temporary)
        if case_id == "queue_multiplier":
            _queue(project, work)
        elif case_id == "cli_prefix":
            _cli(project, work)
        else:
            _library(project, work, case_id)


def grade(project, case_id):
    """Return prior creation behavior and fresh transfer behavior separately."""
    if case_id not in CASES:
        raise ValueError(f"unknown transfer case: {case_id}")
    project = Path(project).resolve(strict=False)
    seed_name = CASES[case_id][0]
    sys.path.insert(0, str(ROOT))
    from evaluations.ci import repository

    try:
        old = repository.grade(project, "create", seed_name)
    except (OSError, subprocess.TimeoutExpired, RuntimeError) as exc:
        raise InfrastructureError("Old-behavior grader failed") from exc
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
        "skills-handoff:offline",
        "timeout",
        "160",
        "python",
        "-c",
        "import sys; from pathlib import Path; "
        "from transfer_cases import _inside; _inside(Path('/candidate'), sys.argv[1])",
        case_id,
    ]
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=180)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise InfrastructureError("Transfer grader could not complete") from exc
    if result.returncode == 0:
        new = True
    elif (
        result.returncode == 1 and "Traceback (most recent call last):" in result.stderr
    ):
        new = False
    else:
        raise InfrastructureError(
            f"Transfer grader exited {result.returncode}: {result.stderr[-300:]}"
        )
    return {"old": old, "new": new}
