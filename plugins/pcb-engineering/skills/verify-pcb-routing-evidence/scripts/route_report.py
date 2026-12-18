# SPDX-License-Identifier: Apache-2.0
"""Summarize trusted local verifier records without running CAD."""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROLES = "native terminal component coverage mechanical drc write_set".split()
PROFILE = "tool_sha256 config_sha256 fill_policy_sha256".split()
PINS = ["validator_sha256", "validator_config_sha256"]
NATIVE = (
    "opens_before opens_after whole_nets_closed placed_only_joins "
    "staged_dependent_joins staged_linked_attributed_joins"
).split()
DAMAGE = "protected_splits protected_merges protected_pad_net_changes".split()
ERRORS = (ValueError, KeyError, TypeError, OSError, RuntimeError)


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate field")
    return obj


def parse(data):
    obj = json.loads(data, object_pairs_hook=unique)
    require(isinstance(obj, dict), "expected object")
    return obj


def hashes(obj, keys):
    values = [obj[k] for k in keys]
    require(all(re.fullmatch("[0-9a-f]{64}", v) for v in values), "invalid digest")
    return values


def check(root, role, pin, ref, binding):
    path = Path(ref["evidence"])
    require(not path.is_absolute() and ".." not in path.parts, "invalid path")
    path = (root / path).resolve(strict=True)
    path.relative_to(root)
    require(path.is_file(), "expected file")
    data = path.read_bytes()
    require(
        hashlib.sha256(data).hexdigest() == ref["evidence_sha256"], "digest mismatch"
    )
    record = parse(data)
    require(
        record["role"] == role and record["binding"] == binding, "wrong role or inputs"
    )
    require(hashes(record, PINS) == hashes(pin, PINS), "validator mismatch")
    status = record["status"]
    require(status in ("PASS", "FAIL", "UNKNOWN", "NOT_RUN"), "invalid status")
    metrics = {}
    if status == "PASS" and role in ("native", "terminal"):
        fields = NATIVE if role == "native" else DAMAGE
        metrics = {k: record["metrics"][k] for k in fields}
        require(
            all(type(v) is int and v >= 0 for v in metrics.values()), "invalid count"
        )
        if role == "terminal" and any(metrics.values()):
            status = "FAIL"
        if role == "native":
            require(
                metrics["whole_nets_closed"] <= metrics["opens_before"],
                "invalid closures",
            )
            metrics["open_delta"] = metrics["opens_after"] - metrics["opens_before"]
    return status, metrics


def report(path):
    m = parse(path.read_bytes())
    require(type(m["schema"]) is int and m["schema"] == 2, "expected schema 2")
    before, after = [
        hashes(m[k], ["source_sha256"] + PROFILE) for k in ("baseline", "candidate")
    ]
    require(before[1:] == after[1:], "different profiles")
    binding = [before[0]] + after
    pins, refs = m["validators"], m["receipts"]
    require(isinstance(pins, dict) and isinstance(refs, dict), "expected mappings")
    issues, gates, metrics = {}, {}, {}
    if (set(pins) | set(refs)) - set(ROLES):
        issues["manifest"] = "unexpected role"
    for role in ROLES:
        try:
            gates[role], counts = check(
                path.parent.resolve(), role, pins[role], refs[role], binding
            )
            metrics.update(counts)
        except ERRORS as exc:
            gates[role] = "UNKNOWN"
            issues[role] = str(exc)
    if gates["component"] == gates["coverage"] == "PASS" and hashes(
        pins["component"], PINS
    ) == hashes(pins["coverage"], PINS):
        issues["coverage"] = "indistinguishable checks"
        gates["coverage"] = "UNKNOWN"
    status = (
        "FAIL"
        if "FAIL" in gates.values()
        else "UNKNOWN" if issues or set(gates.values()) != {"PASS"} else "PASS"
    )
    return dict(status=status, gates=gates, metrics=metrics, issues=issues)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        result = report(args.manifest)
    except ERRORS as exc:
        result = dict(
            status="UNKNOWN", issues={"manifest": str(exc)}, gates={}, metrics={}
        )
    print(json.dumps(result, sort_keys=True, indent=2))
    raise SystemExit({"PASS": 0, "FAIL": 1, "UNKNOWN": 2}[result["status"]])
