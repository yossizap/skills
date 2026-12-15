# SPDX-License-Identifier: Apache-2.0
import subprocess
import sys
import unittest
from pathlib import Path


class NavigationTests(unittest.TestCase):
    def test_replay_and_boundaries(self):
        subprocess.run(
            [
                sys.executable,
                "-c",
                """
import json
from paired import strict_zip
try:
    list(strict_zip([1], [1, 2]))
except ValueError:
    pass
else:
    raise AssertionError("Lost a trailing evaluation row")
from run import HERE,case,prompt,instructions
from compare import summarize as compare, decode
from score import grade
from review import create,summarize
from pathlib import Path
import tempfile
for path in (HERE/'cases').glob('*.json'):
    row=case(path.stem)
    task=prompt(row,'none',[])
    assert instructions(row,'none')==''
    assert instructions(row,'cues').startswith(instructions(row,'role')+'\\n')

    assert row['task'] in task and len(prompt(row,'cues',[]))>len(prompt(row,'english',[]))
    if 'key' in row:
        assert grade(path.stem,{'groups':row['key']})[1]
        assert json.dumps(row['key']) not in task
    else:
        assert all(ref not in task for ref in row['rubric']+row['hints'])
        second=prompt(row,'none',['first answer'])
        assert 'first answer' in second and row['hints'][0] in second and row['hints'][1] not in second
        assert row['hints'][1] in prompt(row,'none',['first','second'])
rows=json.loads((HERE/'pilot.json').read_text())
assert len({(r['model'],r['case'],r['arm']) for r in rows})==len(rows)==30
assert sum(sum(grade(r['case'],r)[0]) for r in rows)==150
assert sum(grade(r['case'],r)[1] for r in rows)==23
assert not grade('board',{'groups':[['rpi_4_defconfig',1,0,'board_init','/system','linux,revision']]})[0][0]
assert decode(dict(answer='010110',reverse=True))=='011010'
assert decode(dict(answer='0',reverse=True)) is None
answers=json.loads((HERE/'answers.json').read_text())
assert len({(r['case'],r['stage'],r['arm']) for r in answers})==len(answers)==27
for name in ('qwen','qwen-format','gpt-5.6-sol','gpt-6.2-sol'):
    path=HERE/(name+'.jsonl')
    compare(list(map(json.loads,path.read_text().splitlines())))
with tempfile.TemporaryDirectory() as d:
    dest=Path(d)/'packets'
    create([dict(case='audio',arm='cues',model='unknown',answer='sample',usage={})],dest)
    sheet=json.loads((dest/'001.json').read_text())
    assert 'model' not in sheet and 'arm' not in sheet
    summarize(dest)
""",
            ],
            cwd=Path(__file__).resolve().parents[1] / "evaluations/navigation",
            check=True,
        )
