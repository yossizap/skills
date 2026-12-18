# SPDX-License-Identifier: Apache-2.0
"""Run only inside a disposable offline environment with reviewed candidates."""
import sys, json, subprocess, tempfile, shutil, os
from pathlib import Path
from grade import grade


def check(src, name):
    grade(src, name, "create")
    with tempfile.TemporaryDirectory(prefix="outside path ") as td:
        d = Path(td)

        def run(*args, status=0):
            r = subprocess.run(
                args,
                cwd=d,
                capture_output=True,
                text=True,
                timeout=45,
                env=dict(
                    os.environ, PIP_NO_INDEX="1", PYTHONPATH="", PYTHONNOUSERSITE="1"
                ),
            )
            if r.returncode != status:
                raise ValueError(str(args) + str(r.returncode) + r.stderr[-250:])
            return r.stdout.strip()

        if name == "queue":
            a = dict(id="a", tries=2)
            b = dict(id="b", tries=3, after=["a"])
            for data, ans in [
                ([b, a], 5),
                ([dict(a, after=[]), b, dict(id="c", tries=1, after=["b", "a"])], 6),
                ([dict(a, after=["b"]), b], None),
                (
                    [
                        dict(id=str(i), tries=1, after=[str(i + 1)] if i < 4999 else [])
                        for i in range(5000)
                    ],
                    5000,
                ),
            ] + [
                ([a, dict(b, after=x)], None)
                for x in (["b"], ["x"], ["a", "a"], None, "a", [True], {})
            ]:
                (d / "jobs").write_text(json.dumps(data))
                out = run(
                    sys.executable,
                    src / "queuecheck.py",
                    "jobs",
                    status=2 if ans is None else 0,
                )
                if ans is not None and out != str(ans):
                    raise ValueError(out)
        elif name == "cli":
            shutil.copytree(src, d / "s")
            run(
                sys.executable,
                "-m",
                "pip",
                "wheel",
                "--no-deps",
                "--no-build-isolation",
                "./s",
            )
            run(sys.executable, "-m", "venv", "--without-pip", "venv")
            run(
                sys.executable,
                "-m",
                "pip",
                "--python",
                "venv/bin/python",
                "install",
                "--no-deps",
                next(d.glob("*.whl")),
            )
            shutil.rmtree(d / "s")
            (d / "lines").write_text(" x \nx\nX\n\ny\n xy\n")
            for args, want in [
                (["--exclude", " x ", "lines", "--exclude", "y"], "2"),
                (["lines", "--exclude", "x", "--exclude", "x"], "3"),
                (["--exclude", "", "lines"], "5"),
            ]:
                if run("venv/bin/spoolcount", *args) != want:
                    raise ValueError(args)
            run("venv/bin/spoolcount", "--exclude", "x", "missing", status=2)
        else:
            shutil.copytree(src, d / "s")
            run(
                "cmake",
                "-S",
                "s",
                "-B",
                "build",
                "-DCMAKE_INSTALL_PREFIX=" + str(d / "prefix"),
            )
            run("cmake", "--build", "build", "--target", "install")
            shutil.rmtree(d / "s")
            shutil.rmtree(d / "build")
            (d / "prefix").rename(d / "moved")
            (d / "CMakeLists.txt").write_text(
                "cmake_minimum_required(VERSION 3.15)\nproject(demo CXX)\nfind_package(pulse CONFIG REQUIRED)\nadd_executable(demo demo.cpp)\ntarget_link_libraries(demo PRIVATE pulse::pulse)\n"
            )
            (d / "demo.cpp").write_text(
                """#include <pulse/pulse.hpp>
#include <climits>
int main(){int r=7;using pulse::try_clamp;static_assert(noexcept(try_clamp(0,0,0,r)),"");return try_clamp(0,4,2,r)||r!=7||!try_clamp(INT_MIN,-4,10,r)||r!=-4||!try_clamp(INT_MAX,-3,2,r)||r!=2||!try_clamp(5,0,10,r)||r!=5||!try_clamp(0,3,3,r)||r!=3||pulse::clamp(-3)!=0;}"""
            )
            run(
                "cmake", "-S", ".", "-B", "b", "-DCMAKE_PREFIX_PATH=" + str(d / "moved")
            )
            run("cmake", "--build", "b")
            run("./b/demo")


if __name__ == "__main__":
    paths = sorted(Path(sys.argv[1]).glob("*-*/out"))
    expected = {
        f"{task}-{seed}-{arm}"
        for task in ("queue", "library", "cli")
        for seed in ("role", "skill")
        for arm in ("plain", "skill")
    }
    if any(p.parent.name.endswith(("-create", "-use")) for p in paths):
        expected.update(
            f"{task}-{seed}-{stage}"
            for task in ("queue", "library", "cli")
            for seed in ("role", "skill")
            for stage in ("create", "use")
        )
    missing = expected - {p.parent.name for p in paths}
    if missing:
        print("Missing trials", sorted(missing))
    failed = bool(missing)
    for p in paths:
        name, seed, stage = p.parent.name.split("-")
        try:
            if stage in ("create", "use"):
                grade(p.resolve(), name, stage)
            else:
                check(p.resolve(), name)
        except Exception as exc:
            print(p.parent.name, "FAIL", str(exc).replace("\n", " ")[-500:], flush=True)
            failed = True
        else:
            print(p.parent.name, "PASS", flush=True)
    sys.exit(failed)
