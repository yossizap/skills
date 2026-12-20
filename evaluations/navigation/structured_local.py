# SPDX-License-Identifier: Apache-2.0
"""Bounded, read-only structured navigation trials on a local llama.cpp endpoint."""
import argparse
import fnmatch
import hashlib
import json
import re
import subprocess
import time
import urllib.request
from pathlib import Path

from autonomous import FACTS, OWNERS, TASKS
from extracts import SETS
from run import case as full_case, instructions

HERE = Path(__file__).resolve().parent
SCHEMA = {
    "type": "object",
    "properties": {
        "action": {"enum": ["files", "search", "read", "calculate", "final"]},
        "pattern": {"type": "string"},
        "path": {"type": "string"},
        "start": {"type": "integer"},
        "count": {"type": "integer"},
        "a": {"type": "integer"},
        "b": {"type": "integer"},
        "op": {"enum": ["+", "-", "*", "//", "<<", ">>"]},
        "answer": {"type": "string"},
        "citations": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["action"],
    "additionalProperties": False,
}
FOLLOWUP_TOOL_SCHEMA = {
    "type": "object",
    "properties": {
        "action": {"enum": ["files", "search", "read", "calculate"]},
        "mode": {"enum": ["literal", "regex", "terms"]},
        "pattern": {"type": "string"},
        "terms": {"type": "array", "items": {"type": "string"}},
        "path": {"type": "string"},
        "start": {"type": "integer"},
        "count": {"type": "integer"},
        "a": {"type": "integer"},
        "b": {"type": "integer"},
        "op": {"enum": ["+", "-", "*", "//", "<<", ">>"]},
    },
    "required": ["action"],
    "additionalProperties": False,
}
FOLLOWUP_FINAL_SCHEMA = {
    "type": "object",
    "properties": {
        "action": {"enum": ["final"]},
        "facts": {
            "type": "array",
            "items": {"enum": [0, 1]},
            "minItems": 6,
            "maxItems": 6,
        },
        "explanation": {"type": "string"},
        "citations": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["action", "facts", "explanation", "citations"],
    "additionalProperties": False,
}
FOLLOWUP_SCHEMA = {"anyOf": [FOLLOWUP_TOOL_SCHEMA, FOLLOWUP_FINAL_SCHEMA]}
GUIDE = """Use exactly one JSON action per turn. Tools: files(pattern substring),
search(pattern literal,path optional), read(path,start,count), calculate(a,op,b), final(answer,citations).
Paths are relative to this source tree. Search returns at most 30 line-numbered hits;
read returns at most 100 complete lines. Cite actual path:line evidence in final.
Return the task's requested answer format in final.answer. Do not invent unseen source evidence.
You have at most eight decisions including final. Source is read-only and offline."""
FOLLOWUP_GUIDE = """Use one JSON action per turn. Read-only tools:
files(pattern="*") lists available source files; a filename substring also works.
search(mode="literal",pattern="alpha",path="."), search(mode="regex",pattern="alpha|beta"),
or search(mode="terms",terms=["alpha","beta"]) for OR over literal terms.
read(path,start,count) returns complete numbered source lines; calculate(a,op,b) uses integer arithmetic.
Search returns at most 30 line-numbered hits, read at most 100 lines, each within a 4 KB output budget.
If a search has no matches, inspect the hint and try one literal or list files; do not infer an empty tree.
Finish with final(facts=[six 0/1 integers in claim order],explanation="...",citations=["path:line",...]).
Cite only observed source lines and separate unsupported claims. You have at most eight decisions
including final. The eighth decision is forced to final. Source is read-only and offline."""
EVIDENCE_GUIDE = FOLLOWUP_GUIDE.replace(
    "Cite only observed source lines and separate unsupported claims.",
    "Cite injected evidence IDs or observed source lines and separate unsupported claims.",
)
ARMS = ("role", "current", "index", "both")
ORDER = {
    "ingress": ("role", "index", "both", "current"),
    "thumbnail": ("current", "both", "index", "role"),
}
ADAPTED_ORDER = {"audio": ("rg", "zoekt"), "gate": ("zoekt", "rg")}
SOURCE_GLOBS = (
    "*.c",
    "*.h",
    "*.v",
    "*.vh",
    "*.sv",
    "*.cpp",
    "*.py",
    "*.csv",
    "*.conf",
    "*.bb",
    "*.bbappend",
    "*.inc",
    "*.bbclass",
    "*.cfg",
    "*.patch",
    "*.dts",
    "*.dtsi",
    "*.mk",
    "*.xco",
    "*defconfig",
    "Kconfig*",
    "Makefile*",
)
SOURCE_REVISIONS = {
    "uhd": "006d7f7646fb66f2ae635cb44ef6442a6ad4fba7",
    "ImageMagick": "a2d96f40e707ba54b57e7d98c3277d3ea6611ace",
    "audio": "d48e798",
}


def bounded_lines(lines, budget=4096):
    """Return only complete source lines, with an explicit omitted-lines marker."""
    shown = []
    used = 0
    for i, line in enumerate(lines):
        size = len((line + "\n").encode())
        if used + size > budget:
            shown.append(f"[output budget: {len(lines) - i} complete lines omitted]")
            break
        shown.append(line)
        used += size
    return "\n".join(shown)


def safe_file(root, name):
    if not isinstance(name, str) or not name or name.startswith("/") or "\\" in name:
        raise ValueError("Invalid relative path")
    parts = Path(name).parts
    if any(p in (".", "..") for p in parts):
        raise ValueError("Invalid relative path")
    try:
        path = root.joinpath(*parts).resolve(strict=True)
    except (FileNotFoundError, NotADirectoryError) as exc:
        raise ValueError("Unavailable text file in source tree") from exc
    if (
        root not in path.parents
        or not path.is_file()
        or path.stat().st_size > 2_000_000
    ):
        raise ValueError("Unavailable text file")
    return path


def safe_scope(root, name):
    if not isinstance(name, str) or not name or name.startswith("/") or "\\" in name:
        raise ValueError("Invalid search scope")
    if any(p == ".." for p in Path(name).parts):
        raise ValueError("Invalid search scope")
    try:
        path = (root / name).resolve(strict=True)
    except (FileNotFoundError, NotADirectoryError) as exc:
        raise ValueError("Unavailable search scope in source tree") from exc
    if path != root and root not in path.parents:
        raise ValueError("Search scope leaves source tree")
    if not (path.is_file() or path.is_dir()):
        raise ValueError("Unavailable search scope")
    return path.relative_to(root).as_posix()


def source_files(root):
    cmd = ["rg", "--files"]
    for pattern in SOURCE_GLOBS:
        cmd.extend(["--glob", pattern])
    proc = subprocess.run(
        cmd,
        cwd=root,
        capture_output=True,
        text=True,
        errors="replace",
        timeout=30,
        check=True,
    )
    for name in proc.stdout.splitlines():
        p = root / name
        if p.is_file() and not p.is_symlink():
            yield p


def source_match(path):
    return any(fnmatch.fnmatchcase(path.name, pattern) for pattern in SOURCE_GLOBS)


def search_rg(root, pattern, scope=None, mode="literal", terms=None):
    cmd = ["rg", "-n", "-i", "--no-heading", "--with-filename"]
    if mode != "regex":
        cmd.append("-F")
    for glob in SOURCE_GLOBS:
        cmd.extend(["--glob", glob])
    if mode == "terms":
        for term in terms:
            cmd.extend(["-e", term])
        cmd.extend(["--", scope or "."])
    else:
        cmd.extend(["--", pattern, scope or "."])
    proc = subprocess.Popen(
        cmd,
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        errors="replace",
    )
    hits = []
    try:
        for line in proc.stdout:
            match = re.match(r"^(?:\./)?(.+?):([0-9]+):(.*)$", line)
            if match:
                name, number, content = match.groups()
                hits.append((name, int(number), content.rstrip("\n")))
            if len(hits) >= 30:
                proc.terminate()
                break
        proc.wait(timeout=30)
        if proc.returncode not in (0, 1, -15):
            raise RuntimeError(f"rg exited {proc.returncode}")
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait()
        proc.stdout.close()
        proc.stderr.close()
    return hits


def search_zoekt(
    root, binary, index_dir, pattern, scope=None, mode="literal", terms=None
):
    if mode == "regex":
        query = pattern
    elif mode == "terms":
        query = "(?:" + "|".join(re.escape(term) for term in terms) + ")"
    else:
        query = re.escape(pattern)
    proc = subprocess.run(
        [str(binary), "-index_dir", str(index_dir), "--", "(?i)" + query],
        capture_output=True,
        text=True,
        timeout=30,
        check=True,
    )
    hits = []
    for line in proc.stdout.splitlines():
        match = re.match(r"^(.+?):([0-9]+):\s?(.*)$", line)
        if not match:
            continue
        name, number, _ = match.groups()
        prefix = str(root) + "/"
        if name.startswith(prefix):
            name = name[len(prefix) :]
        if (
            scope
            and scope != "."
            and name != scope
            and not name.startswith(scope + "/")
        ):
            continue
        if int(number) < 1:
            continue
        try:
            p = safe_file(root, name)
            original = p.read_text(errors="replace").split("\n")[int(number) - 1]
        except (ValueError, IndexError, OSError):
            continue
        if not source_match(p):
            continue
        if mode == "literal" and pattern.lower() not in original.lower():
            continue
        if mode == "terms" and not any(
            term.lower() in original.lower() for term in terms
        ):
            continue
        if mode == "regex" and not re.search(pattern, original, re.IGNORECASE):
            continue
        hits.append((name, int(number), original))
        if len(hits) >= 30:
            break
    return hits


def tool(root, decision, index=None, *, followup=False, misses=0, repeat_next=None):
    kind = decision["action"]
    if kind == "files":
        needle = decision.get("pattern", "").lower()
        if not needle or len(needle) > 100:
            raise ValueError("Provide a short filename pattern")
        names = sorted(
            p.relative_to(root).as_posix()
            for p in source_files(root)
            if (
                followup
                and any(ch in needle for ch in "*?[]")
                and fnmatch.fnmatchcase(p.name.lower(), needle)
            )
            or needle in p.name.lower()
        )[:60]
        return bounded_lines(names) or "No files", False
    if kind == "search":
        mode = decision.get("mode") if followup else "literal"
        if mode not in ("literal", "regex", "terms"):
            raise ValueError("Choose search mode: literal, regex, or terms (OR)")
        pattern = decision.get("pattern", "")
        terms = decision.get("terms") if mode == "terms" else None
        if mode == "terms":
            if (
                not isinstance(terms, list)
                or not 1 <= len(terms) <= 6
                or any(
                    not isinstance(term, str)
                    or not term
                    or len(term) > 100
                    or "\n" in term
                    for term in terms
                )
            ):
                raise ValueError("terms needs one to six short literal strings")
        elif (
            not isinstance(pattern, str)
            or not pattern
            or len(pattern) > 100
            or "\n" in pattern
        ):
            raise ValueError("Provide a short search pattern")
        if mode == "regex":
            try:
                re.compile(pattern)
            except re.error as exc:
                raise ValueError(f"Invalid regex: {exc}") from exc
        scope = decision.get("path") or None
        if scope:
            scope = safe_scope(root, scope)
        hits = (
            search_rg(root, pattern, scope, mode, terms)
            if index is None
            else search_zoekt(root, *index, pattern, scope, mode, terms)
        )
        if followup and not hits:
            label = "terms" if mode == "terms" else f"{mode} pattern {pattern!r}"
            hint = f"No matches for {label}. Try files(pattern='*') or one specific literal."
            if mode == "literal" and any(char in pattern for char in "|*+?()[]{}"):
                hint += " Regex operators are ordinary characters in literal mode; use mode='regex' or mode='terms'."
            if misses >= 1:
                hint += " Repeated miss: list filenames, then read a likely owner or search a single source symbol."
            return hint, index is not None
        return (
            bounded_lines([f"{p}:{n}: {line}" for p, n, line in hits]) or "No matches",
            index is not None,
        )
    if kind == "read":
        if followup and repeat_next is not None:
            return (
                f"Repeated unchanged read. Use start={repeat_next} to inspect later source lines.",
                False,
            )
        path = safe_file(root, decision.get("path", ""))
        lines = path.read_text(errors="replace").split("\n")
        if followup and lines and lines[-1] == "":
            lines.pop()
        start = decision.get("start", 1)
        requested = decision.get("count", 60)
        count = (
            min(requested, 100) if followup and type(requested) is int else requested
        )
        if (
            type(start) is not int
            or type(count) is not int
            or start < 1
            or not 1 <= count <= 100
        ):
            raise ValueError(
                "Invalid line window; use start >= 1 and count from 1 to 100"
            )
        end = min(len(lines), start + count - 1)
        window = [
            f"{path.relative_to(root)}:{n}: {lines[n - 1]}"
            for n in range(start, end + 1)
        ]
        result = bounded_lines(window, budget=3900 if followup else 4096) or "No lines"
        if followup:
            shown = [int(n) for n in re.findall(r"(?m)^[^\n:]+:([0-9]+):", result)]
            if window and not shown and "[output budget:" in result:
                result = f"[Source line {start} exceeds the 4 KB output budget and was omitted.]"
            next_line = shown[-1] + 1 if shown else start + 1
            if next_line <= len(lines):
                result += f"\n[Read capped at 100 complete lines and about 4 KB; continue with start={next_line}, count=100.]"
        return (
            result,
            False,
        )
    if kind == "calculate":
        a, b, op = (decision.get(k) for k in ("a", "b", "op"))
        if type(a) is not int or type(b) is not int or abs(a) > 10**9 or abs(b) > 10**9:
            raise ValueError("Invalid integers")
        if op in ("<<", ">>") and not 0 <= b <= 32:
            raise ValueError("Invalid shift")
        if op == "//" and b == 0:
            raise ValueError("Division by zero")
        if op not in ("+", "-", "*", "//", "<<", ">>"):
            raise ValueError("Invalid operator")
        value = {
            "+": lambda: a + b,
            "-": lambda: a - b,
            "*": lambda: a * b,
            "//": lambda: a // b,
            "<<": lambda: a << b,
            ">>": lambda: a >> b,
        }[op]()
        return str(value), False
    raise ValueError("Unknown tool")


def generate(messages, schema=SCHEMA):
    body = {
        "messages": messages,
        "temperature": 0,
        "max_tokens": 4096,
        "chat_template_kwargs": {"enable_thinking": True},
        "reasoning_budget_tokens": 512,
        "reasoning_budget_message": "\nGive the requested JSON action now.\n",
        "response_format": {
            "type": "json_schema",
            "json_schema": {
                "name": "navigation_action",
                "strict": True,
                "schema": schema,
            },
        },
    }
    req = urllib.request.Request(
        "http://127.0.0.1:18475/v1/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=900) as response:
        data = json.load(response)
    choice = data["choices"][0]
    content = choice["message"].get("content") or ""
    try:
        decision = json.loads(content)
    except ValueError:
        decision = {"action": "invalid", "answer": content}
    return (
        decision,
        data["usage"],
        bool(choice["message"].get("reasoning_content")),
        choice["finish_reason"],
    )


def score(case, final, observed, reads):
    if case in ADAPTED_ORDER:
        answer = final.get("answer", "")
        got = answer if re.fullmatch(r"[01]{6}", answer) else ""
        expected = SETS[case][3]
        matches = [len(got) == 6 and got[i] == expected[i] for i in range(6)]
        owner = "runs.csv" if case == "audio" else "axi_packet_gate.v"
    else:
        try:
            got = json.loads(final.get("answer", ""))
        except (TypeError, ValueError):
            got = None
        facts = FACTS[case]
        matches = [
            type(got) is list
            and len(got) == len(facts)
            and type(got[i]) is int
            and got[i] == value
            for i, value in enumerate(facts)
        ]
        owner = OWNERS[case]
    citations = final.get("citations", [])
    citation_ok = False
    if isinstance(citations, list):
        citation_ok = any(isinstance(c, str) and c in observed for c in citations)
    return {
        "fact_matches": matches,
        "facts": sum(matches),
        "owner_read": any(owner in p for p in reads),
        "citation_observed": citation_ok,
    }


def score_followup(case, final, observed, reads):
    facts = final.get("facts")
    key = SETS[case][3]
    valid = (
        isinstance(facts, list)
        and len(facts) == 6
        and all(type(value) is int and value in (0, 1) for value in facts)
    )
    matches = [valid and facts[i] == int(key[i]) for i in range(6)]
    owner = "runs.csv" if case == "audio" else "axi_packet_gate.v"
    citations = final.get("citations", [])
    return {
        "fact_matches": matches,
        "facts": sum(matches),
        "owner_read": any(owner in path for path in reads),
        "citation_observed": isinstance(citations, list)
        and any(isinstance(cite, str) and cite in observed for cite in citations),
    }


def evidence_ids(text):
    return set(re.findall(r"(?m)^([AE][0-9]+):", text))


def score_evidence(case, final, observed, reads, ids):
    result = score_followup(case, final, observed, reads)
    citations = final.get("citations", [])
    result["evidence_id_cited"] = isinstance(citations, list) and any(
        isinstance(cite, str) and cite in ids for cite in citations
    )
    return result


def grade_record(row, observed, reads):
    version = row.get("format_version", 1)
    if version == 3:
        return score_evidence(
            row["case"], row["final"], observed, reads, set(row["evidence_ids"])
        )
    if version == 2:
        return score_followup(row["case"], row["final"], observed, reads)
    return score(row["case"], row["final"], observed, reads)


def run_cell(case, arm, root, index, output, *, followup=False, evidence=None):
    if case in ADAPTED_ORDER:
        row = full_case(case)
        role, skill = row["role"], row["skill"]
        subject = (
            "audio pipeline runs and parity"
            if case == "audio"
            else "packet gate address behavior"
        )
        context, claims = SETS[case][1:3]
        task = (
            f"For the {subject}, inspect the source and decide these six claims in order. "
            f"Context: {context} Claims: "
            + "; ".join(f"{i+1}. {c}" for i, c in enumerate(claims))
        )
        if followup:
            task += " Return six binary facts (1 true, 0 false) in final.facts, with an explanation and observed source citations."
        else:
            task += " Return six binary digits (1 true, 0 false) in final.answer, with observed source citations."
    else:
        role, skill, task = TASKS[case]
    guidance = instructions(
        {"role": role, "skill": skill},
        "current" if arm in ("current", "both", "rg", "zoekt") else "role",
    )
    guide = (
        EVIDENCE_GUIDE
        if evidence is not None
        else FOLLOWUP_GUIDE if followup else GUIDE
    )
    messages = [
        {
            "role": "system",
            "content": guidance + "\n" + guide,
        },
        {
            "role": "user",
            "content": (
                (
                    "Independent measured observations (values and edges, not answer bits):\n"
                    + evidence
                    + "\nReconcile each final fact with a concrete observation and cite its evidence ID.\nQuestion:\n"
                    + task
                )
                if evidence is not None
                else task
            ),
        },
    ]
    prompt_hash = hashlib.sha256(
        json.dumps(messages, sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()
    started = time.monotonic()
    usage = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
    actions = []
    observed = set()
    reads = set()
    final = {}
    mode_seen = False
    status = "limit"
    model_calls = 0
    misses = 0
    read_history = {}
    for turn in range(8):
        schema = (
            FOLLOWUP_FINAL_SCHEMA
            if followup and turn == 7
            else FOLLOWUP_SCHEMA if followup else SCHEMA
        )
        decision, tokens, thinking, stop = generate(messages, schema)
        model_calls += 1
        mode_seen |= thinking
        for key in usage:
            usage[key] += tokens.get(key, 0)
        if stop != "stop":
            status = "truncated"
            break
        if not thinking:
            status = "mode_unverified"
            break
        if not isinstance(decision, dict) or decision.get("action") not in (
            "files",
            "search",
            "read",
            "calculate",
            "final",
        ):
            status = "invalid_decision"
            actions.append({"action": "invalid", "decision": decision})
            break
        if decision["action"] == "final":
            if followup and (
                not isinstance(decision.get("facts"), list)
                or len(decision["facts"]) != 6
                or any(
                    type(value) is not int or value not in (0, 1)
                    for value in decision["facts"]
                )
                or not isinstance(decision.get("explanation"), str)
                or not isinstance(decision.get("citations"), list)
            ):
                status = "invalid_final"
                actions.append({"action": "invalid_final", "decision": decision})
                break
            final = decision
            status = "complete"
            actions.append({"action": "final", "decision": decision})
            break
        if turn == 7:
            status = "decision_limit"
            break
        try:
            read_key = (
                json.dumps(decision, sort_keys=True)
                if followup and decision["action"] == "read"
                else None
            )
            result, index_used = tool(
                root,
                decision,
                index if arm in ("index", "both", "zoekt") else None,
                followup=followup,
                misses=misses,
                repeat_next=read_history.get(read_key),
            )
            if decision["action"] == "search":
                misses = misses + 1 if result.startswith("No matches") else 0
            if decision["action"] == "read":
                citations = re.findall(r"(?m)^([^\n:]+:[0-9]+):", result)
                observed.update(citations)
                reads.update(citations)
                if read_key is not None and citations:
                    read_history[read_key] = int(citations[-1].rsplit(":", 1)[1]) + 1
            elif decision["action"] == "search":
                observed.update(re.findall(r"(?m)^([^\n:]+:[0-9]+):", result))
        except (subprocess.SubprocessError, RuntimeError) as exc:
            result, index_used = f"Infrastructure error: {exc}", False
            status = "infrastructure_error"
        except (ValueError, OSError) as exc:
            result, index_used = f"Tool error: {exc}", False
        actions.append(
            {
                "action": decision["action"],
                "decision": decision,
                "output": result,
                "index_invoked": decision["action"] == "search"
                and arm in ("index", "both", "zoekt"),
                "index_success": index_used,
                "hit_count": len(re.findall(r"(?m)^[^\n:]+:[0-9]+:", result)),
                "output_bytes": len(result.encode()),
            }
        )
        messages.extend(
            [
                {"role": "assistant", "content": json.dumps(decision)},
                {"role": "user", "content": result},
            ]
        )
        if status == "infrastructure_error":
            break
    record = {
        "case": case,
        "arm": arm,
        "status": status,
        "mode_seen": mode_seen,
        "seconds": time.monotonic() - started,
        "usage": usage,
        "actions": actions,
        "model_calls": model_calls,
        "score": (
            score_evidence(case, final, observed, reads, evidence_ids(evidence))
            if evidence is not None
            else (
                score_followup(case, final, observed, reads)
                if followup
                else score(case, final, observed, reads)
            )
        ),
        "final": final,
        "format_version": 3 if evidence is not None else 2 if followup else 1,
        "prompt_sha256": prompt_hash,
        "guide_sha256": hashlib.sha256(guide.encode()).hexdigest(),
        "evidence_sha256": (
            hashlib.sha256(evidence.encode()).hexdigest()
            if evidence is not None
            else None
        ),
        "evidence_ids": sorted(evidence_ids(evidence)) if evidence is not None else [],
        "source": str(root),
        "source_revision": SOURCE_REVISIONS[root.name],
        "skill_sha256": hashlib.sha256(
            (HERE.parents[1] / "skills" / skill / "SKILL.md").read_bytes()
        ).hexdigest(),
        "role_sha256": hashlib.sha256(
            (HERE.parents[1] / "profiles/codex/agents" / (role + ".toml")).read_bytes()
        ).hexdigest(),
    }
    output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    return record


def observed_locations(actions):
    observed, reads = set(), set()
    for action in actions:
        cites = re.findall(r"(?m)^([^\n:]+:[0-9]+):", action.get("output", ""))
        if action["action"] in ("search", "read"):
            observed.update(cites)
        if action["action"] == "read":
            reads.update(cites)
    return observed, reads


def export_public(folder, destination):
    """Export answer and line locations without raw tool output or private paths."""
    rows = []
    for case, arms in {**ORDER, **ADAPTED_ORDER}.items():
        for arm in arms:
            path = folder / f"{case}-{arm}.json"
            if not path.exists():
                continue
            row = json.loads(path.read_text())
            observed, reads = observed_locations(row["actions"])
            if grade_record(row, observed, reads) != row["score"]:
                raise ValueError(f"Stored score differs from replay: {case}/{arm}")
            if any(
                secret in json.dumps(row["final"]) for secret in ("/mnt/", "/home/")
            ):
                raise ValueError(f"Private path in final: {case}/{arm}")
            exported = {
                "case": case,
                "arm": arm,
                "status": row["status"],
                "source_revision": row["source_revision"],
                "role_sha256": row["role_sha256"],
                "skill_sha256": row["skill_sha256"],
                "model": "Qwen3.5-9B-Q4_K_M",
                "format_version": row.get("format_version", 1),
                "mode_seen": row["mode_seen"],
                "seconds": row["seconds"],
                "usage": row["usage"],
                "model_calls": row.get(
                    "model_calls",
                    len(row["actions"]) + (row["status"] != "complete"),
                ),
                "actions": [
                    {
                        k: action.get(k)
                        for k in (
                            "action",
                            "index_invoked",
                            "index_success",
                            "hit_count",
                            "output_bytes",
                        )
                    }
                    for action in row["actions"]
                ],
                "observed_locations": sorted(observed),
                "read_locations": sorted(reads),
                "final": row["final"],
                "score": row["score"],
            }
            if row.get("format_version") == 3:
                exported.update(
                    {
                        k: row[k]
                        for k in (
                            "prompt_sha256",
                            "guide_sha256",
                            "evidence_sha256",
                            "evidence_ids",
                        )
                    }
                )
            rows.append(exported)
    destination.write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)
    )


def replay(folder):
    """Recompute score from private cells or exported line-location records."""
    expected = {
        (case, arm) for case, arms in {**ORDER, **ADAPTED_ORDER}.items() for arm in arms
    }
    seen = set()
    rows = []
    if folder.is_file():
        records = [json.loads(line) for line in folder.read_text().splitlines()]
    else:
        records = [
            json.loads(path.read_text())
            for case, arm in sorted(expected)
            if (path := folder / f"{case}-{arm}.json").exists()
        ]
    if records and all(row.get("format_version") in (2, 3) for row in records):
        expected = {(case, arm) for case, arms in ADAPTED_ORDER.items() for arm in arms}
    for row in records:
        key = row["case"], row["arm"]
        if key not in expected or key in seen:
            raise ValueError(f"Unexpected or duplicate cell: {key}")
        seen.add(key)
        if "observed_locations" in row:
            observed, reads = set(row["observed_locations"]), set(row["read_locations"])
        else:
            observed, reads = observed_locations(row["actions"])
        computed = grade_record(row, observed, reads)
        if computed != row["score"]:
            raise ValueError(f"Stored score differs from replay: {key}")
        rows.append(
            {
                "case": row["case"],
                "arm": row["arm"],
                "status": row["status"],
                "facts": computed["facts"],
                "total": len(computed["fact_matches"]),
                "owner_read": computed["owner_read"],
                "citation_observed": computed["citation_observed"],
                "evidence_id_cited": computed.get("evidence_id_cited"),
                "tool_calls": sum(a["action"] != "final" for a in row["actions"]),
                "model_calls": row.get(
                    "model_calls", len(row["actions"]) + (row["status"] != "complete")
                ),
                "successful_index_queries": sum(
                    bool(a.get("index_success")) for a in row["actions"]
                ),
                "seconds": row["seconds"],
                "usage": row["usage"],
            }
        )
    print(
        json.dumps(
            {
                "complete_cells": len(seen),
                "expected_cells": len(expected),
                "rows": rows,
            },
            indent=2,
        )
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source", type=Path, help="staged public source tree with uhd and ImageMagick"
    )
    parser.add_argument(
        "--index",
        type=Path,
        help="directory containing uhd and ImageMagick Zoekt shards",
    )
    parser.add_argument("--zoekt", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument(
        "--replay", action="store_true", help="recompute scores without inference"
    )
    parser.add_argument(
        "--export", type=Path, help="write compact public-ID JSONL from private cells"
    )
    parser.add_argument(
        "--followup",
        action="store_true",
        help="run only the structured audio/gate follow-up",
    )
    parser.add_argument(
        "--evidence",
        action="store_true",
        help="inject independently measured traces in follow-up cells",
    )
    args = parser.parse_args()
    if args.replay:
        replay(args.out)
        return
    if args.export:
        export_public(args.out, args.export)
        return
    if args.evidence and not args.followup:
        parser.error("--evidence requires --followup")
    if not all((args.source, args.index, args.zoekt)):
        parser.error("--source, --index and --zoekt are required for inference")
    guidance_files = []
    cases = (
        ("audio", "gate")
        if args.followup
        else ("ingress", "thumbnail", "audio", "gate")
    )
    measured = {}
    if args.evidence:
        from measure_claims import measure

        for case in cases:
            value = measure(case, args.source)
            if not isinstance(value, str) or not evidence_ids(value):
                raise RuntimeError(f"No measured evidence IDs for {case}")
            measured[case] = value
    for case in cases:
        row = (
            full_case(case)
            if case in ADAPTED_ORDER
            else {"role": TASKS[case][0], "skill": TASKS[case][1]}
        )
        guidance_files.extend(
            (
                HERE.parents[1] / "profiles/codex/agents" / (row["role"] + ".toml"),
                HERE.parents[1] / "skills" / row["skill"] / "SKILL.md",
            )
        )
    guidance_hashes = {
        p: hashlib.sha256(p.read_bytes()).hexdigest() for p in guidance_files
    }
    args.out.mkdir(parents=True, exist_ok=True)
    for case in cases:
        tree = (
            "uhd"
            if case in ("ingress", "gate")
            else "ImageMagick" if case == "thumbnail" else "audio"
        )
        root = (args.source / tree).resolve(strict=True)
        index_name = {
            "uhd": "uhd_public",
            "ImageMagick": "imagemagick_public",
            "audio": "audio",
        }[tree]
        index = (
            args.zoekt.resolve(strict=True),
            (args.index / index_name).resolve(strict=True),
        )
        for arm in ORDER[case] if case in ORDER else ADAPTED_ORDER[case]:
            if any(
                hashlib.sha256(p.read_bytes()).hexdigest() != digest
                for p, digest in guidance_hashes.items()
            ):
                raise RuntimeError("Role or skill guidance changed during the schedule")
            output = args.out / f"{case}-{arm}.json"
            if output.exists():
                prior = json.loads(output.read_text())
                row = (
                    full_case(case)
                    if case in ADAPTED_ORDER
                    else {"role": TASKS[case][0], "skill": TASKS[case][1]}
                )
                role_path = (
                    HERE.parents[1] / "profiles/codex/agents" / (row["role"] + ".toml")
                )
                skill_path = HERE.parents[1] / "skills" / row["skill"] / "SKILL.md"
                if (
                    prior.get("case"),
                    prior.get("arm"),
                    prior.get("source_revision"),
                    prior.get("role_sha256"),
                    prior.get("skill_sha256"),
                    prior.get("format_version", 1),
                ) != (
                    case,
                    arm,
                    SOURCE_REVISIONS[tree],
                    guidance_hashes[role_path],
                    guidance_hashes[skill_path],
                    3 if args.evidence else 2 if args.followup else 1,
                ):
                    raise RuntimeError(f"Incompatible saved cell: {output}")
                if args.evidence and (
                    prior.get("evidence_sha256")
                    != hashlib.sha256(measured[case].encode()).hexdigest()
                    or prior.get("guide_sha256")
                    != hashlib.sha256(EVIDENCE_GUIDE.encode()).hexdigest()
                ):
                    raise RuntimeError(
                        f"Incompatible saved evidence or guide: {output}"
                    )
                continue
            record = run_cell(
                case,
                arm,
                root,
                index,
                output,
                followup=args.followup,
                evidence=measured.get(case),
            )
            print(case, arm, record["status"], record["score"], flush=True)
            if record["status"] in ("mode_unverified", "infrastructure_error"):
                raise RuntimeError(f"Stopped after {case}/{arm}: {record['status']}")


if __name__ == "__main__":
    main()
