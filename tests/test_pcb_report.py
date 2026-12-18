# SPDX-License-Identifier: Apache-2.0
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "skills/verify-pcb-routing-evidence/scripts/route_report.py"
)


def digest(data):
    return hashlib.sha256(data).hexdigest()


class Report(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        profile = dict(
            tool_sha256="a" * 64, config_sha256="b" * 64, fill_policy_sha256="c" * 64
        )
        self.m = dict(
            schema=2,
            baseline=dict(profile, source_sha256="d" * 64),
            candidate=dict(profile, source_sha256="e" * 64),
            validators={},
            receipts={},
        )
        for (
            role
        ) in "native terminal component coverage mechanical drc write_set".split():
            pins = dict(
                validator_sha256=digest(role.encode()), validator_config_sha256="f" * 64
            )
            self.m["validators"][role] = pins
            self.save(
                role,
                dict(pins, role=role, status="PASS", binding=[x * 64 for x in "deabc"]),
            )
        self.change(
            "native",
            metrics=dict(
                opens_before=10,
                opens_after=7,
                whole_nets_closed=1,
                placed_only_joins=2,
                staged_dependent_joins=1,
                staged_linked_attributed_joins=2,
            ),
        )
        self.change(
            "terminal",
            metrics=dict(
                protected_splits=0, protected_merges=0, protected_pad_net_changes=0
            ),
        )

    def save(self, role, data):
        raw = json.dumps(data).encode()
        (self.root / role).write_bytes(raw)
        self.m["receipts"][role] = dict(evidence=role, evidence_sha256=digest(raw))

    def change(self, role, **kw):
        self.save(role, dict(json.loads((self.root / role).read_text()), **kw))

    def check(self, code):
        path = self.root / "manifest.json"
        path.write_text(json.dumps(self.m))
        p = subprocess.run(
            [sys.executable, "-OB", str(SCRIPT), str(path)], capture_output=True
        )
        self.assertEqual(p.returncode, code, p.stderr or p.stdout)
        self.assertEqual(
            json.loads(p.stdout)["status"], ["PASS", "FAIL", "UNKNOWN"][code]
        )
        return p.stdout

    def test_repeat(self):
        a = self.check(0)
        self.assertEqual(a, self.check(0))
        self.assertEqual(json.loads(a)["metrics"]["open_delta"], -3)

    def test_damage_and_missing(self):
        del self.m["receipts"]["coverage"]
        self.check(2)
        self.change(
            "terminal",
            metrics=dict(
                protected_splits=1, protected_merges=0, protected_pad_net_changes=0
            ),
        )
        self.check(1)

    def test_manifest_override(self):
        self.change("drc", status="FAIL")
        self.m["receipts"]["drc"]["status"] = "PASS"
        self.check(1)

    def test_binding(self):
        self.change("terminal", binding=["0" * 64] * 5)
        self.check(2)

    def test_integrity(self):
        (self.root / "coverage").write_text("{}")
        self.check(2)

    def test_ambiguous_validator(self):
        pins = self.m["validators"]
        pins["coverage"] = pins["component"]
        self.change("coverage", **pins["component"])
        self.check(2)

    def test_escape(self):
        self.m["receipts"]["drc"]["evidence"] = "../drc"
        self.check(2)

    def test_role_swap(self):
        self.m["receipts"]["coverage"] = self.m["receipts"]["component"]
        self.check(2)

    def test_boolean_schema(self):
        self.m["schema"] = True
        self.check(2)
