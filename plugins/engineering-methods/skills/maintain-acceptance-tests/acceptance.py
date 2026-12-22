"""Synthetic count-only evidence exercise. No approval semantics."""

import json
import sys
from pathlib import Path


def require(ok):
    if not ok:
        raise ValueError("invalid scope, identifier, count or duplicate record")


def label(x):
    return isinstance(x, str) and x.strip() and x.isprintable() and "|" not in x


def scope_ok(x):
    return isinstance(x, list) and len(x) == 3 and all(map(label, x))


def render(scope, cases, attempts):
    require(
        scope_ok(scope)
        and isinstance(cases, list)
        and cases
        and isinstance(attempts, list)
    )
    limits = {}
    history = {}
    seen = set()
    review = False
    lines = ["# Draft: " + " / ".join(scope), "", "## Procedure", ""]
    for row in cases:
        require(isinstance(row, list))
        case, action, limit = row
        require(
            label(case)
            and label(action)
            and case not in limits
            and type(limit) is int
            and limit > 0
        )
        limits[case] = limit
        history[case] = []
        lines.append(
            f"- {case}: {action}. Reopen and count samples; require >= {limit}."
        )
    lines += ["", "## Attempt report", ""]
    for row in attempts:
        require(isinstance(row, list))
        uid, key, case, value = row
        require(label(uid) and uid not in seen and scope_ok(key) and label(case))
        require(value is None or (type(value) is int and value >= 0))
        seen.add(uid)
        if key != scope:
            status = "outside scope"
        elif case not in limits:
            status = "unexpected"
            review = True
        else:
            status = (
                "interrupted"
                if value is None
                else "pass"
                if value >= limits[case]
                else "fail"
            )
            history[case].append(uid + ": " + status)
            review |= status != "pass"
        lines.append(
            f"- {uid} ({' / '.join(key)}) {case}: {value if value is not None else '—'} samples; {status}"
        )
    lines += [
        "",
        "## Qualification evidence",
        "",
        "| Case | Minimum samples | Attempts |",
        "|---|---:|---|",
    ]
    for case, items in history.items():
        review |= not items
        lines.append(f"| {case} | {limits[case]} | {', '.join(items) or 'missing'} |")
    lines += [
        "",
        "Review required." if review else "Counts met.",
        "Sign-off: not assessed.",
    ]
    return "\n".join(lines), int(review)


if __name__ == "__main__":
    try:
        (path,) = sys.argv[1:]
        text, code = render(**json.loads(Path(path).read_text(encoding="utf8")))
    except (ValueError, TypeError, OSError) as exc:
        print(exc, file=sys.stderr)
        sys.exit(2)
    print(text)
    sys.exit(code)
