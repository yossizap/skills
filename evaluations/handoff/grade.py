# SPDX-License-Identifier: Apache-2.0
"""Execute independent acceptance checks on reviewed generated projects."""
import json, os, shutil, subprocess, sys, tempfile
from pathlib import Path


def grade(source, name, stage):
    with tempfile.TemporaryDirectory(prefix="consumer test ") as td:
        root = Path(td)
        project = shutil.copytree(source, root / "src")

        def run(*args, expected=0):
            p = subprocess.run(
                args,
                cwd=root,
                capture_output=True,
                text=True,
                timeout=90,
                env=dict(
                    os.environ, PIP_NO_INDEX="1", PYTHONPATH="", PYTHONNOUSERSITE="1"
                ),
            )
            if p.returncode != expected:
                raise RuntimeError(str(args) + " " + p.stdout[-300:] + p.stderr[-500:])
            return p.stdout.strip()

        if name == "ranges":
            for data, count, runs in [
                ([], 0, 0),
                ([[4, 5], [1, 2], [3, 3], [4, 4], [9, 9]], 6, 2),
                ([[-(10**9), 10**9], [1, 3]], 2000000001, 1),
                ([[0, False]], None, None),
                ([[2, 1]], None, None),
                ([1], None, None),
            ]:
                (root / "data").write_text(json.dumps(data))
                modes = [([], count)]
                if stage == "use":
                    modes.append((["--runs"], runs))
                for flags, expected in modes:
                    got = run(
                        sys.executable,
                        project / "ranges.py",
                        *flags,
                        "data",
                        expected=2 if expected is None else 0
                    )
                    if expected is not None and got != str(expected):
                        raise ValueError(got)
        elif name == "queue":
            cases = [
                ([], 0),
                ([dict(id="abc", tries=9), dict(id="a", tries=12)], 21),
                ([dict(id="a", tries=True)], None),
                ([dict(id="", tries=3)], None),
                ([dict(id="a", tries=3)] * 2, None),
                ([dict(id="a", tries=0)], None),
                ({}, None),
            ]
            if stage == "use":
                cases.extend(
                    [
                        (
                            [
                                dict(id="a", tries=3, enabled=False),
                                dict(id="b", tries=4),
                            ],
                            4,
                        ),
                        ([dict(id="a", tries=0, enabled=False)], None),
                        ([dict(id="a", tries=1, enabled=1)], None),
                    ]
                )
            for data, answer in cases:
                (root / "data").write_text(json.dumps(data))
                got = run(
                    sys.executable,
                    project / "queuecheck.py",
                    "data",
                    expected=2 if answer is None else 0,
                )
                if answer is not None and got != str(answer):
                    raise ValueError(got)
        elif name == "cli":
            run(
                sys.executable,
                "-m",
                "pip",
                "wheel",
                "--no-build-isolation",
                "--no-deps",
                "--no-cache-dir",
                project,
            )
            run(sys.executable, "-m", "venv", "--without-pip", "env")
            run(
                sys.executable,
                "-m",
                "pip",
                "--python",
                "env/bin/python",
                "install",
                "--no-deps",
                next(root.glob("*.whl")),
            )
            shutil.rmtree(project)
            exe = root / "env/bin/spoolcount"
            (root / "data").write_text(" x \n\nx\n  \nX\n")
            run(exe, "missing", expected=2)
            if run(exe, "data") != "3":
                raise ValueError("default")
            if stage == "use" and run(exe, "--unique", "data") != "2":
                raise ValueError("unique")
        else:
            run(
                "cmake",
                "-S",
                "src",
                "-B",
                "build",
                "-DCMAKE_INSTALL_PREFIX=" + str(root / "prefix"),
            )
            run("cmake", "--build", "build", "--target", "install")
            if stage == "use":
                candidates = [
                    p.parent
                    for p in project.rglob("CMakeLists.txt")
                    if "add_executable(demo" in p.read_text()
                ]
                if len(candidates) != 1:
                    raise ValueError("inspect downstream demo location")
                shutil.copytree(candidates[0], root / "check")
            else:
                (root / "check").mkdir()
                (root / "check/CMakeLists.txt").write_text(
                    "cmake_minimum_required(VERSION 3.15)\nproject(check CXX)\nfind_package(pulse CONFIG REQUIRED)\nadd_executable(demo main.cpp)\ntarget_link_libraries(demo PRIVATE pulse::pulse)\n"
                )
                (root / "check/main.cpp").write_text(
                    '#include <pulse/pulse.hpp>\n#include <iostream>\nint main(){for(int n:{-4,17,300})std::cout<<pulse::clamp(n)<<" ";}'
                )
            shutil.rmtree(project)
            shutil.rmtree(root / "build")
            (root / "prefix").rename(root / "moved")
            run(
                "cmake",
                "-S",
                "check",
                "-B",
                "out",
                "-DCMAKE_PREFIX_PATH=" + str(root / "moved"),
            )
            run("cmake", "--build", "out")
            if run("./out/demo") != "0 17 255":
                raise ValueError("demo")


if __name__ == "__main__":
    failed = False
    for name in ("queue", "library", "cli"):
        for arm in ("role", "skill"):
            folder = Path(sys.argv[1]) / (name + "-" + arm)
            for stage in ("create", "use"):
                try:
                    grade(folder / stage, name, stage)
                except Exception as e:
                    failed = True
                    print(folder.name, stage, "FAIL", e)
                else:
                    print(folder.name, stage, "PASS")
    sys.exit(int(failed))
