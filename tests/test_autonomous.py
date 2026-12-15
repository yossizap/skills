# SPDX-License-Identifier: Apache-2.0
"""Check the isolated tool loop and replay paired evidence without model access."""
import subprocess
import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / "evaluations/navigation"


class AutonomousTests(unittest.TestCase):
    def test_tool_contract(self):
        subprocess.run(
            [
                sys.executable,
                "-c",
                r"""
from autonomous import public_pass, evaluate
from autonomous_local import act, after_edit
assert after_edit(["test", "read solution.py", "read check.py"]) == ["read check.py"]
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from subprocess import CompletedProcess

assert public_pass('python3 check.py && git diff','PUBLIC PASS\nwarning')
assert not public_pass('cat check.py',"print('PUBLIC PASS')")
assert not public_pass('python3 check.py',"print('PUBLIC PASS')")
assert evaluate('binary','[255,1]\n[-1,-96,95,0,0,1,99,1]',None)['status']=='pass'
with TemporaryDirectory() as td:
    d=Path(td).resolve()
    (d/'lib').mkdir()
    (d/'example.v').write_text('module owner; endmodule\n')
    assert act(d,'fork','read','../outside','').startswith('Choose')
    with patch('autonomous_local.subprocess.run',return_value=CompletedProcess([],0,'1:module owner')) as call:
        for query,location in [('"module owner" .','.'),('"module owner" lib/','lib'),('"module owner"','.'),('"module owner" example.v','example.v')]:
            act(d,'fork','search',query,'')
            assert call.call_args[0][0][-2:]==['module owner',location]
    assert act(d,'binary','write','not allowed','').startswith('Unavailable')
""",
            ],
            cwd=HERE,
            check=True,
        )

    def test_framed_archive(self):
        subprocess.run(
            [sys.executable, "autonomous_report.py", "--framed"],
            cwd=HERE,
            check=True,
            capture_output=True,
        )

    def test_archive(self):
        subprocess.run(
            [sys.executable, "autonomous_report.py"],
            cwd=HERE,
            check=True,
            capture_output=True,
        )
