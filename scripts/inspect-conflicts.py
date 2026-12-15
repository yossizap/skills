#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Report same-named authored skills; never delete host built-ins or caches."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--home', type=Path, default=Path.home())
p.add_argument('--project', type=Path, default=Path.cwd())
a = p.parse_args()
collection = {e['name']: ROOT / e['path'] / 'SKILL.md' for e in json.loads((ROOT / 'skills-manifest.json').read_text())['skills']}
paths = [a.home / x for x in ['.codex/skills', '.agents/skills', '.claude/skills', '.config/opencode/skills', '.omp/agent/skills', '.omp/agent/managed-skills']]
for parent in [a.project.resolve()] + list(a.project.resolve().parents):
    paths.extend(parent / x for x in ['.codex/skills', '.agents/skills', '.claude/skills', '.opencode/skills', '.omp/skills'])
seen = set()
for directory in paths:
    for candidate in sorted(directory.glob('*/SKILL.md')):
        if candidate in seen:
            continue
        seen.add(candidate)
        match = re.search(r'^name:\s*[\'"]?([a-z0-9-]+)', candidate.read_text(), re.M)
        name = match.group(1) if match else candidate.parent.name
        source = collection.get(name)
        if source is None:
            continue
        if source.resolve() == candidate.resolve():
            status = 'same source'
        else:
            status = 'identical copy' if source.read_bytes() == candidate.read_bytes() else 'different version'
        print(f'{name}: {status}: {candidate}')
print('Host built-ins, plugin caches and explicit external config paths may add further variants; inspect the host registry to establish the winner.')
