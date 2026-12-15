#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Generate native Codex agent definitions and selectable primary profiles."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
for source in sorted((ROOT / 'profiles/current/agents').glob('*.md')):
    _, header, body = source.read_text().split('---', 2)
    match = re.search(r'^description: (.+)$', header, re.M)
    if match is None or match.group(1) in ['>', '|', '>-' , '|-']:
        raise ValueError('Expected a single-line description in ' + str(source))
    description = match.group(1).strip()
    trailing = header[match.end():].lstrip('\n')
    for line in trailing.splitlines():
        if line.startswith((' ', '\t')) and line.strip():
            description += ' ' + line.strip()
        else:
            break
    if description.startswith(('"', "'")):
        raise ValueError('Use an unquoted single-line profile description: ' + str(source))
    body = body.strip()
    body += '\n\nCodex agents inherit the parent session permissions, model/provider and MCP servers. Role instructions are not an independent tool sandbox. Preserve the user-selected model and reasoning settings.'
    if "'''" in body:
        raise ValueError('Profile contains a TOML literal-string delimiter')
    instructions = "developer_instructions = '''\n" + body + "\n'''\n"
    agent = 'name = ' + json.dumps(source.stem) + '\ndescription = ' + json.dumps(description) + '\n' + instructions
    d = ROOT / 'profiles/codex/agents'
    d.mkdir(parents=True, exist_ok=True)
    (d / (source.stem + '.toml')).write_text(agent)
    # Primary profile files layer on the user's existing model/provider configuration.
    primary = instructions
    if source.stem in ['researcher', 'reviewer', 'planner', 'designer']:
        primary = 'sandbox_mode = "read-only"\n' + primary
    d = ROOT / 'profiles/codex/primary'
    d.mkdir(parents=True, exist_ok=True)
    if source.stem == 'reverse-engineer':
        primary += '\n[mcp_servers.rea]\nenabled = true\n\n[mcp_servers.ghidra]\nenabled = true\n'
    (d / ('engineering-' + source.stem + '.config.toml')).write_text(primary)
primary = (ROOT / 'profiles/codex/primary/engineering-reverse-engineer.config.toml').read_text()
(ROOT / 'profiles/codex/primary/engineering-reversing.config.toml').write_text(primary)
print('Generated seven Codex personas; retained the older reversing profile as an alias')
