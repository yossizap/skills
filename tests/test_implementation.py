# SPDX-License-Identifier: Apache-2.0
"""Test the isolated implementation benchmark without running generated code."""
from pathlib import Path
import subprocess
import sys
import unittest


class ImplementationTests(unittest.TestCase):
    def run_check(self, source):
        subprocess.run(
            [sys.executable, "-c", source],
            cwd=Path(__file__).resolve().parents[1] / "evaluations/navigation",
            check=True,
        )

    def test_inputs_and_schedule(self):
        self.run_check(
            """
from implement import CASES, schedule
from vectors import vectors, rounded
from grade_code import matches, candidate
from itertools import permutations
first=list(schedule(0))
second=list(schedule(1))
def order(rows,name):
    return tuple(a for n,a in rows if n==name)
assert {order(first,n) for n in CASES}==set(permutations(['role','old','new']))
assert all(order(first,n)==order(second,n)[::-1] for n in CASES)
assert not matches([True],[1])
assert not matches([1],[1,0])
assert candidate('```python\\ndef solve(x): return x\\n```').startswith('def solve')
assert vectors('beat')[1]==[0,255,7,7]
assert vectors('extend')[1][128]==8064
assert len(vectors('quantize')[1])==28672
assert rounded(255,8,9,1,0,0)==[128,3]
assert rounded(255,7,9,1,0,0)==[63,3]
assert vectors('decimate')[1][3]==[0,0,0]
for name in ('tandem','fork','integrate','interpolate','rollback'):
    x,y=vectors(name)
    assert len(x)==len(y) and len(y)>500
"""
        )

    def test_saved_cells(self):
        self.run_check(
            """
import json
from implement import HERE,schedule
for filename,followup in [('results',False),('followup',True)]:
    rows=json.loads((HERE/'implementation'/(filename+'.json')).read_text())
    expected=set()
    for model in (['gpt-5.6-sol'] if followup else ['gpt-5.6-sol','gpt-6.2-sol','qwen']):
        for rep in range(2 if model=='gpt-5.6-sol' else 1):
            for n,a in schedule(rep,followup=followup):
                expected.add((model,rep,n,a))
        if not followup:
            for n,a in schedule(0,stretch=True):
                expected.add((model,0,n,a))
    assert len(rows)==len(expected)
    assert {(r['model'],r['rep'],r['name'],r['arm']) for r in rows}==expected
    for r in rows:
        assert 0<=r['correct']<=r['total']
        assert (r['correct']==r['total'])==(r['status']=='pass')
"""
        )

    def test_local_pairs(self):
        self.run_check(
            """
import json
from local_pair import plan,LIMIT
from run import HERE
from vectors import vectors
archive=HERE/'implementation'
models=json.loads((archive/'models.json').read_text())
rows=json.loads((archive/'local.json').read_text())
scheduled={(model,name,variant) for model in models for name,variant in plan()}
assert len(rows)==len(scheduled)==16*len(models)
assert {(r['model'],r['name'],r['variant']) for r in rows}==scheduled
for r in rows:
    assert r['arm']==('role' if r['variant']=='role' else 'current')
    assert r['total']==len(vectors(r['name'])[1])
    assert 0<=r['correct']<=r['total']
    assert (r['correct']==r['total'])==(r['status']=='pass')
    assert 0<r['tokens'][1]<=LIMIT
"""
        )

    def test_answer_budget_pairs(self):
        self.run_check(
            """
import json
from run import HERE
from local_pair import run
from pathlib import Path
import tempfile
archive=HERE/'implementation'
def load(name):
    rows=json.loads((archive/name).read_text())
    index={(r['model'],r['name'],r['arm']):r for r in rows}
    assert len(index)==len(rows)==48
    return index
base=load('local.json')
extended=load('extended.json')
assert base.keys()==extended.keys()
for key,r in extended.items():
    b=base[key]
    assert r['variant']==b['variant'] and r['total']==b['total']
    assert r['tokens'][0]==b['tokens'][0]
    assert 0<r['tokens'][1]<=r['limit']==3072
    assert sum(r['tokens'])<=8192
    assert 0<=r['correct']<=r['total']
    assert (r['correct']==r['total'])==(r['status']=='pass')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)
    (path/'test-beat-role.json').write_text('{}')
    try:
        run(path,'test',path,3072)
    except ValueError as exc:
        assert 'separate directory' in str(exc)
    else:
        raise AssertionError('mixed limits')
"""
        )

    def test_local_stages(self):
        self.run_check(
            """
import json
from local_stages import HERE, score
archive=HERE/'implementation'
models=json.loads((archive/'models.json').read_text())
rows=json.loads((archive/'stages.json').read_text())
assert {r['model'] for r in rows}==set(models)
assert len(rows)==52*len(models)
score(rows)
"""
        )

    def test_public_feedback_and_hidden_replay(self):
        self.run_check(
            """
import json
from repair import examples, held, feedback, TASKS, ARCHIVE
from repair_report import validate
for name in TASKS:
    x,y=examples(name)
    hidden,expected=held(name)
    assert x!=hidden[:len(x)]
    if name=='extend':
        assert set(x).isdisjoint(hidden)
    msg=feedback(name,dict(status='wrong',first=0,observed='missing'))
    assert str(y[0]) in msg and 'missing' in msg
    assert str(expected) not in msg
rows=json.loads((ARCHIVE/'repair.json').read_text())
models=json.loads((ARCHIVE/'models.json').read_text())
validate(rows,models)
try:
    validate(rows[:-1],models)
except ValueError:
    pass
else:
    raise AssertionError('Incomplete pairs accepted')
"""
        )

    def test_matched_effect(self):
        self.run_check(
            """
import json
from effect import ARCHIVE, samples, cycling
from effect_report import validate, wording_report
from effect_probes import FUNCTIONS
import re
assert cycling(''.join('x[%d], ' % i for i in range(2000)))
assert not cycling('def solve(x): return list(x)')
for public in (False,True):
    x,y=samples('packets',public)
    lengths=[]
    n=0
    for v,r,last in x:
        if v and r:
            n+=1
            if last:
                lengths.append(n)
                n=0
    assert lengths==y
    x,y=samples('pack',public)
    assert y==[[v&255,(v>>8)&255] for s,v in x]
for name,(_,claims,key) in FUNCTIONS.items():
    def oracle(i):
        if name=='scale':
            return (3*((i+128)%256-128)+2)//4
        return min(max((i&65535)-12,0),99)
    for clause,bit in zip(claims,key):
        i,out=map(int,re.findall(r'-?\\d+',clause))
        assert (oracle(i)==out)==(bit=='1')
data=json.loads((ARCHIVE/'effect.json').read_text())
models=json.loads((ARCHIVE/'models.json').read_text())
validate(data['code'],data['probes'],models)
wording_report(data['wording'],None)
"""
        )
