# SPDX-License-Identifier: Apache-2.0
"""Restore six source trees for a new consumer-only comparison."""
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
root = Path(sys.argv[1]).resolve()
root.mkdir()
usage = json.loads((here / "pilot.json").read_text())
for key, files in json.loads((here / "creators.json").read_text()).items():
    stage = (root / key / "create").resolve()
    stage.relative_to(root)
    stage.mkdir(parents=True)
    for name, text in files.items():
        path = (stage / name).resolve()
        path.relative_to(stage)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    stage.with_suffix(".json").write_text(json.dumps(usage[key + "/create"]))
