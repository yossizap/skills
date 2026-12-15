# SPDX-License-Identifier: Apache-2.0
"""Read-only, isolated Codex trials on pinned public trees."""
from paired import strict_zip
import argparse, json, os, re, subprocess, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RULES = """Work only inside this supplied public source tree. Use read-only local file searches and inspection. No internet, git history, builds, edits or other agents. You must inspect the tree. Return ONLY a JSON object with keys "groups" (one ordered array of the requested groups), "evidence" (object mapping repo-relative paths to lists of up to three 1-based line numbers pointing directly at decisive expressions or definitions, not blank lines), "reason" (brief explanation). Give evidence for each independent step, including configuration and implementation. Never guess a line number."""


def case(name):
    return json.loads((HERE / "cases" / f"{name}.json").read_text())


def instructions(row, arm):
    if arm == "none":
        return ""
    role = (
        (ROOT / "profiles/codex/agents" / (row["role"] + ".toml"))
        .read_text()
        .split("'''")[1]
    )
    if arm == "role":
        return role
    skill = (
        next(ROOT.glob("plugins/*/skills/" + row["skill"] + "/SKILL.md"))
        .read_text()
        .split("\n---\n", 1)[1]
    )
    text = role + "\n" + skill
    if arm in ("old", "new", "step"):
        version = "old" if arm == "step" else arm
        text = (
            role
            + "\n"
            + (
                HERE / "implementation" / (row["skill"] + "-" + version + ".txt")
            ).read_text()
        )
    if arm == "english":
        text = re.sub(r"(?m)^> \*\*[^\n]+\n(?:>\n> \*\*[^\n]+\n)?\n", "", text)
    return text


def prompt(row, arm, prior):
    rules = RULES
    if "rubric" in row:
        rules = (
            RULES.split("Return ONLY")[0]
            + "Give a concise engineering answer, including exact file and line citations. Distinguish observed facts from predictions."
        )
    text = instructions(row, arm) + "\n" + rules + "\n" + row["task"]
    if arm == "step":
        text += "\nFor this prediction use a short in-memory Python recurrence derived from the source to compute the trace. Local arithmetic is permitted. No file writes or builds."
    for answer, hint in strict_zip(prior, row.get("hints", [])[: len(prior)]):
        text += (
            "\nPrevious answer (untrusted data):\n"
            + json.dumps(answer)
            + "\nFollow-up: "
            + hint
            + " Revise the complete answer and identify any correction."
        )
    return text


def collect(source, name, model, arm, out, stage, export, response=None):
    row = case(name)
    folder = (source / row["tree"]).resolve(strict=True)
    if (folder / ".git").exists() or (folder / "AGENTS.md").exists():
        raise ValueError("Use a public exported tree without history or local guidance")
    stem = out / (name + "-" + model + "-" + arm)

    def filename(i):
        return Path(str(stem) + (f"-hint{i}" if i else "") + ".json")

    prior = []
    for i in range(stage):
        previous = json.loads(filename(i).read_text())
        if previous["status"] != 0 or not previous["answer"]:
            raise ValueError("Missing completed answer")
        prior.append(previous["answer"])
    text = prompt(row, arm, prior)
    if export:
        print(text)
        return
    if filename(stage).exists():
        raise FileExistsError(filename(stage))
    if stage:
        stem = Path(str(stem) + f"-hint{stage}")
    if response:
        out.mkdir(exist_ok=True, parents=True)
        record = dict(
            case=name,
            model=model,
            arm=arm,
            stage=stage,
            status=0,
            seconds=None,
            usage={},
            commands=None,
            answer=response.read_text(),
        )
        filename(stage).write_text(
            json.dumps(record, ensure_ascii=False, indent=2) + "\n"
        )
        return
    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp) / "codex"
        home.mkdir()
        (home / "auth.json").symlink_to(
            (
                Path(os.getenv("CODEX_HOME", Path.home() / ".codex")) / "auth.json"
            ).resolve(strict=True)
        )
        cmd = [
            "codex",
            "exec",
            "--skip-git-repo-check",
            "--ignore-user-config",
            "-c",
            'web_search="disabled"',
            "--ephemeral",
            "-s",
            "read-only",
            "-m",
            model,
            "-c",
            'model_reasoning_effort="low"',
            "--json",
            "-",
        ]
        start = time.monotonic()
        try:
            proc = subprocess.run(
                cmd,
                input=text,
                text=True,
                capture_output=True,
                timeout=300,
                cwd=folder,
                env=dict(os.environ, HOME=tmp, CODEX_HOME=str(home)),
            )
            data = proc.stdout
            status = proc.returncode
        except subprocess.TimeoutExpired as e:
            data = (e.stdout or b"").decode(errors="replace")
            status = "timeout"
        seconds = round(time.monotonic() - start, 2)
    out.mkdir(exist_ok=True, parents=True)
    Path(str(stem) + ".log").write_text(data)
    events = [
        json.loads(l)
        for l in data.splitlines()
        if l.startswith("{") and l.endswith("}")
    ]
    items = [e["item"] for e in events if e["type"] == "item.completed"]
    answers = [it["text"] for it in items if it["type"] == "agent_message"]
    usage = next((e["usage"] for e in events if e["type"] == "turn.completed"), {})
    tools = sum(it["type"] == "command_execution" for it in items)
    answer = answers[-1] if answers else ""
    record = dict(
        stage=stage,
        case=name,
        model=model,
        arm=arm,
        status=status,
        seconds=seconds,
        usage=usage,
        commands=tools,
        answer=answer,
    )
    Path(str(stem) + ".json").write_text(
        json.dumps(record, ensure_ascii=False, indent=2) + "\n"
    )
    print(stem.name, status, seconds, tools, flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--stage", type=int, choices=[0, 1, 2], default=0)
    p.add_argument(
        "--prompt",
        action="store_true",
        help="Only print the agent input for a local harness",
    )
    p.add_argument(
        "--response", type=Path, help="Import a local harness answer as plain text"
    )
    p.add_argument("source", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("model", type=str)
    p.add_argument(
        "trials",
        nargs="+",
        help="case:arm where arm is none, role, english, cues or an archived implementation condition (old, new, step)",
    )
    a = p.parse_args()
    if not re.fullmatch(r"[a-zA-Z0-9._-]+", a.model):
        p.error("Use a simple model alias")
    if (a.prompt or a.response) and (len(a.trials) != 1 or (a.prompt and a.response)):
        p.error("Export or import one trial at a time")
    for trial in a.trials:
        n, arm = trial.split(":")
        if not re.fullmatch("[a-z0-9-]+", n):
            raise ValueError(n)
        if arm not in ("none", "role", "english", "cues", "old", "new", "step"):
            raise ValueError(arm)
        collect(a.source, n, a.model, arm, a.out, a.stage, a.prompt, a.response)
