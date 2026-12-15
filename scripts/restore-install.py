#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Undo an installation using its record, preserving later user replacements."""
import argparse
import json
from pathlib import Path
import shutil

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('record', type=Path)
p.add_argument('--dry-run', action='store_true')
a = p.parse_args()
for entry in reversed(json.loads(a.record.read_text())):
    if entry['action'] not in ['install', 'replace']:
        continue
    dest = Path(entry['destination'])
    if not dest.is_symlink() or dest.resolve() != Path(entry['source']).resolve():
        print('Preserving changed destination:', dest)
        continue
    print('Restore:', dest)
    if not a.dry_run:
        dest.unlink()
        if entry.get('backup'):
            shutil.move(entry['backup'], str(dest))
