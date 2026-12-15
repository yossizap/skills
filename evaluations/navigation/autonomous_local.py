# SPDX-License-Identifier: Apache-2.0
"""Allow a local assistant to choose real workspace operations without a host shell."""
import json
import shlex
import fnmatch
import subprocess
from effect import check, send, samples, grade
from effect_usage import post
from grade_code import candidate

GUIDE = """Use exactly one action per response. The next message gives the result. Choose the next action based on that result. Commands:
files substring   list matching paths (use * for all)
search text   find text in all local files. Optional quotes and file path, e.g. search "module" lib/example.v
read path   show a file, optionally followed by a starting line number
disassemble   inspect sample.o with objdump
write   followed by a newline and the complete replacement Python code for solution.py. Start with def solve(x): and omit comments.
test   run the public Python check on solution.py
finish   followed by a space and your final answer
Do not invent tool output. Do not repeat an unchanged action. After a test passes, finish. For research put the requested JSON list and evidence on a single finish line."""
GRAMMAR = r"""root ::= ("files " | "search " | "read ") [^\n]+ | "disassemble" | "write\ndef solve(x):\n" [^#\x00]+ | "test" | "finish " [^\n]+"""


def act(root, n, action, arg, image):
    if action in ("files", "search"):
        args = shlex.split(arg)
        if not args:
            return "Provide a search term."
        location = ["."]
        if action == "search" and len(args) > 1 and (root / args[-1]).exists():
            path = (root / args.pop()).resolve()
            if path != root and root not in path.parents:
                return "Use only listed paths."
            location = [str(path.relative_to(root))]
        arg = " ".join(args)
        cmd = (
            ["rg", "--files"]
            if action == "files"
            else ["rg", "-inF", "--max-columns", "300", "--", arg, *location]
        )
        p = subprocess.run(
            cmd, cwd=root, capture_output=True, text=True, errors="replace", timeout=15
        )
        lines = sorted(p.stdout.splitlines())
        if action == "files" and arg != "*":
            lines = [
                l for l in lines if arg.lower() in l.lower() or fnmatch.fnmatch(l, arg)
            ]
        return "\n".join(lines[:50])[:5000] or "No matches."
    if action == "read":
        parts = shlex.split(arg)
        path = (root / parts[0]).resolve()
        if root not in path.parents or not path.is_file() or path.suffix == ".o":
            return "Choose a listed text file."
        start = max(1, int(parts[1])) if len(parts) > 1 else 1
        lines = path.read_text(errors="replace").splitlines()
        return (
            "\n".join(
                f"{i+1} {line}"
                for i, line in enumerate(lines)
                if start <= i + 1 < start + 130
            )[:6000]
            or "No more lines."
        )
    if action == "disassemble" and n == "binary":
        return subprocess.check_output(
            ["objdump", "-d", "-Mintel", "sample.o"], cwd=root, text=True
        )
    if (root / "solution.py").exists():
        if action == "write":
            (root / "solution.py").write_text(candidate(arg) + "\n")
            return "Saved solution.py. Run test."
        if action == "test":
            g = grade(
                dict(answer=(root / "solution.py").read_text()),
                image,
                examples=samples(n, True),
            )
            return (
                "PUBLIC PASS"
                if g["status"] == "pass"
                else str(g) + " Read check.py for the input and required output."
            )
    return "Unavailable action for this task."


def after_edit(history):
    """A saved replacement invalidates earlier tests and reads of the solution."""
    return [
        a
        for a in history
        if a != "test" and not (a.startswith("read ") and "solution.py" in a)
    ]


def local(root, n, text, image, log, framed=False):
    check("qwen9")
    coding = (root / "solution.py").exists()
    goal = (
        "Read the relevant files, write the entire function with the write action, then use test. The caller supplies x later."
        if coding
        else "Inspect the relevant evidence and finish with your answer. No edits."
    )
    messages = [dict(role="user", content=text + "\n" + GUIDE + "\n" + goal)]
    tools = []
    usage = dict(input_tokens=0, output_tokens=0)
    final = ""
    history = []
    with log.open("w") as trace:
        for step in range(16):
            grammar = GRAMMAR
            if not coding:
                grammar = grammar.replace(
                    r' | "write\ndef solve(x):\n" [^#\x00]+ | "test"', ""
                )
            if framed and coding:
                grammar = grammar.replace(
                    r"[^#\x00]+", r'" " [^#\n]* ("\n" (" " [^#\n]*)?)*'
                )
            if step == 15:
                grammar = r'root ::= "finish " [^\n]+'
            r = send("qwen9", messages, grammar, progress=log.with_suffix(".partial"))
            if not r["tokens"]:
                rendered = post("apply-template", messages=messages)["prompt"]
                r["tokens"] = [
                    len(
                        post(
                            "tokenize",
                            content=rendered,
                            add_special=True,
                            parse_special=True,
                        )["tokens"]
                    ),
                    len(
                        post(
                            "tokenize",
                            content=r["answer"],
                            add_special=False,
                            parse_special=False,
                        )["tokens"]
                    ),
                ]
            usage["input_tokens"] += r["tokens"][0]
            usage["output_tokens"] += r["tokens"][1]
            print(json.dumps(r), file=trace, flush=True)
            answer = r["answer"].strip()
            parts = answer.split(maxsplit=1)
            action = parts[0]
            arg = parts[1] if len(parts) > 1 else ""
            if action == "finish":
                final = arg
                break
            if history.count(answer) >= 2:
                messages.append(
                    dict(role="user", content="That action already ran twice. " + goal)
                )
                continue
            history.append(answer)
            try:
                result = act(root, n, action, arg, image)
            except (ValueError, IndexError, OSError):
                result = "Invalid arguments. Use a listed path and numeric line."
            tools.append(
                dict(
                    action=action,
                    command=answer if action in ("search", "read", "files") else action,
                    public_pass=result == "PUBLIC PASS",
                )
            )
            print(json.dumps(result), file=trace, flush=True)
            next_step = goal
            if action == "write" and result.startswith("Saved"):
                history = after_edit(history)
                next_step = "Run test to check your new file."
            if action == "test":
                next_step = (
                    "Use finish now."
                    if result == "PUBLIC PASS"
                    else "Use write to fix this failure, then test."
                )
            messages.extend(
                [
                    dict(role="assistant", content=answer),
                    dict(
                        role="user",
                        content="Tool result:\n" + result + "\n" + next_step,
                    ),
                ]
            )
    return final, tools, usage
