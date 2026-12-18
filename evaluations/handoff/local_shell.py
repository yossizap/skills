# SPDX-License-Identifier: Apache-2.0
"""Offline handoff harness for a loopback llama.cpp chat endpoint."""
import json
import os
import subprocess
import time
import urllib.request
from pathlib import Path

GUIDE = """Work in /project, the existing repository root. Commands start there.
The project and /tmp persist. Network is disabled. Use installed tools only.
Respond with RUN on its own first line followed by one raw bash script, without
Markdown wrappers. Combine related commands. Use quoted heredocs for files.
When finished, reply DONE on its own line followed by a short evidence summary.
Inspect the existing implementation before editing it. Patch the maintained files
in place. Keep each action focused. Run a distinguishing check through the actual
entry point. If it passes and the deliverables are complete, stop."""


def generate(messages, thinking, limit=6144, budget=512):
    data = dict(
        messages=messages,
        temperature=0,
        max_tokens=limit,
        chat_template_kwargs=dict(enable_thinking=thinking),
    )
    if thinking:
        data["reasoning_budget_tokens"] = budget
        data["reasoning_budget_message"] = (
            "\nI have enough information. I will now give only the requested answer or action.\n"
        )
    req = urllib.request.Request(
        "http://127.0.0.1:18475/v1/chat/completions",
        data=json.dumps(data).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=1500) as response:
        result = json.load(response)
    choice = result["choices"][0]
    message = choice["message"]
    return dict(
        answer=message.get("content") or "",
        usage=result["usage"],
        thinking_seen=bool(message.get("reasoning_content")),
        stop=choice["finish_reason"],
    )


def shell(project, scratch, script, image):
    cmd = [
        "docker",
        "run",
        "--rm",
        "--network",
        "none",
        "--cap-drop",
        "ALL",
        "--pids-limit",
        "128",
        "--memory",
        "1g",
        "--user",
        f"{os.getuid()}:{os.getgid()}",
        "-e",
        "HOME=/tmp",
        "-e",
        "PIP_NO_INDEX=1",
        "-v",
        f"{project.resolve()}:/project",
        "-v",
        f"{scratch.resolve()}:/tmp",
        "-w",
        "/project",
        image,
        "timeout",
        "60",
        "bash",
        "-c",
        script,
    ]
    proc = subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        errors="replace",
        timeout=90,
    )
    return f"Exit {proc.returncode}\n" + proc.stdout[-4800:]


def action(text):
    kind, _, body = text.strip().partition("\n")
    if kind.strip() == "DONE":
        return "done", body
    if kind.strip() == "RUN":
        text = body
    lines = text.strip().splitlines()
    if lines and lines[0] in ("```bash", "```sh", "```shell", "```"):
        if len(lines) < 3 or lines[-1] != "```":
            return "retry", ""
        return "run", "\n".join(lines[1:-1])
    if kind.strip() == "RUN" and text.strip():
        return "run", text
    return "retry", ""


def trial(
    dest,
    task,
    instructions,
    thinking,
    image="skills-handoff:offline",
    turns=12,
    limit=6144,
):
    project = dest / "out"
    scratch = dest / "scratch"
    scratch.mkdir()
    local = project / "AGENTS.md"
    if local.is_file() and not local.is_symlink():
        instructions += "\nProject guidance:\n" + local.read_text()
    messages = [
        dict(role="system", content=instructions + "\n" + GUIDE),
        dict(role="user", content=task),
    ]
    listing = shell(project, scratch, "find . -type f | sort | head -50", image)
    messages[-1][
        "content"
    ] = f"Initial /project listing:\n{listing}\nActive request: {task}"
    start = time.monotonic()
    calls = []
    previous = None
    for step in range(turns):
        result = generate(messages, thinking, limit)
        answer = result.pop("answer")
        calls.append(result)
        messages.append(dict(role="assistant", content=answer))
        kind, script = action(answer)
        if result["stop"] != "stop":
            kind = "truncated"
            break
        if kind == "done":
            break
        output = shell(project, scratch, script, image) if kind == "run" else GUIDE
        if previous == (kind, script, output):
            kind = "repeated"
            break
        previous = (kind, script, output)
        messages.append(
            dict(
                role="user",
                content=(
                    f"{output}\nRemaining turns: {turns-step-1}. Active request: {task}"
                ),
            )
        )
        (dest / "log").write_text(json.dumps(messages))
    row = dict(
        messages=messages,
        calls=calls,
        seconds=time.monotonic() - start,
        thinking=thinking,
        done=kind == "done",
        last_action=kind,
    )
    (dest / "result.json").write_text(json.dumps(row))
    return row
