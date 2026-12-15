#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Register an existing REA and GhidraMCP installation without changing model settings."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import re
import subprocess

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--host', choices=['codex', 'opencode', 'omp', 'claude'], action='append', required=True)
p.add_argument('--rea-node', type=Path, required=True)
p.add_argument('--rea-entry', type=Path, required=True)
p.add_argument('--ghidra-command', type=Path, required=True)
p.add_argument('--ghidra-install-dir', type=Path, required=True)
p.add_argument('--java-home', type=Path, required=True)
p.add_argument('--ghidra-server', default='http://127.0.0.1:8080/')
p.add_argument('--dry-run', action='store_true')
p.add_argument('--always-on', action='store_true', help='Leave REA/Ghidra enabled in normal Codex/OpenCode sessions')
a = p.parse_args()
hosts = list(dict.fromkeys(a.host))
for path in [a.rea_node, a.rea_entry, a.ghidra_command, a.ghidra_install_dir / 'Ghidra/application.properties', a.java_home / 'bin/java']:
    if not path.exists():
        p.error('Missing prerequisite: ' + str(path))
for host in hosts:
    if host in ['codex', 'opencode', 'claude'] and not shutil.which(host):
        p.error('Client executable not installed: ' + host)
clients = {'codex': 'codex', 'opencode': 'opencode', 'omp': 'omp', 'claude': 'claude_code'}
rea = [str(a.rea_node), str(a.rea_entry), 'setup', '--skill=false', '--yes', '--json']
for host in hosts:
    rea += ['--client', clients[host]]
if a.dry_run:
    rea += ['--dry-run']
env = dict(os.environ, GHIDRA_INSTALL_DIR=str(a.ghidra_install_dir), JAVA_HOME=str(a.java_home))
command = [str(a.ghidra_command), '--ghidra-server', a.ghidra_server]
commands = []
for host in hosts:
    if host == 'codex':
        commands.append(['codex', 'mcp', 'add', 'ghidra', '--', *command])
    elif host == 'opencode':
        commands.append(['opencode', 'mcp', 'add', '--global', 'ghidra', '--', *command])
    elif host == 'claude':
        commands.append(['claude', 'mcp', 'add', '--scope', 'user', '--transport', 'stdio', 'ghidra', '--', *command])
    else:
        directory = Path(os.environ.get('PI_CODING_AGENT_DIR', str(Path.home() / '.omp/agent')))
        config = directory / 'mcp.json'
        # Validate before REA changes anything.
        if config.exists():
            json.loads(config.read_text())
print('REA registration:', json.dumps(rea))
print('Direct Ghidra registration:', json.dumps(commands))
if 'omp' in hosts:
    print('OMP native MCP destination:', config)
if a.dry_run:
    result = subprocess.run(rea, env=env, check=True, capture_output=True, text=True)
    report = json.loads(result.stdout)
    print('REA setup:', report.get('status'))
    for action in report.get('plannedActions', []):
        print(action.get('label'), action.get('target'))
else:
    # Client-native writers preserve unrelated configuration. REA keeps its own backups.
    backups = Path.home() / '.local/state/engineering-skills/integration-backups' / datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
    backups.mkdir(parents=True, exist_ok=True)
    paths = {
        'codex': Path(os.environ.get('CODEX_HOME', str(Path.home() / '.codex'))) / 'config.toml',
        'opencode': Path(os.environ.get('XDG_CONFIG_HOME', str(Path.home() / '.config'))) / 'opencode/opencode.jsonc',
        'claude': (Path(os.environ['CLAUDE_CONFIG_DIR']) / '.claude.json') if os.environ.get('CLAUDE_CONFIG_DIR') else Path.home() / '.claude.json',
    }
    for host in hosts:
        path = config if host == 'omp' else paths[host]
        if path.exists():
            shutil.copy2(path, backups / (host + '-' + path.name))
    result = subprocess.run(rea, env=env, check=True, capture_output=True, text=True)
    report = json.loads(result.stdout)
    (backups / 'rea-setup.json').write_text(result.stdout)
    (backups / 'rea-setup.json').chmod(0o600)
    print('REA setup:', report.get('status'))
    for cmd in commands:
        subprocess.run(cmd, check=True)
    if 'omp' in hosts:
        data = json.loads(config.read_text()) if config.exists() else {}
        data.setdefault('mcpServers', {})['ghidra'] = {'type': 'stdio', 'command': command[0], 'args': command[1:]}
        config.parent.mkdir(parents=True, exist_ok=True)
        config.write_text(json.dumps(data, indent=2) + '\n')
    if not a.always_on:
        if 'codex' in hosts:
            path = paths['codex']
            text = path.read_text()
            for name in ['rea', 'ghidra']:
                pattern = r'(?ms)(^\[mcp_servers\.' + name + r'\]\n)(.*?)(?=^\[|\Z)'
                def disabled(match):
                    body = match.group(2)
                    if re.search(r'^enabled\s*=', body, re.M):
                        body = re.sub(r'^enabled\s*=.*$', 'enabled = false', body, flags=re.M)
                    else:
                        body = 'enabled = false\n' + body
                    return match.group(1) + body
                text, count = re.subn(pattern, disabled, text)
                if count != 1:
                    raise SystemExit('Could not find the native Codex server section: ' + name)
            path.write_text(text)
        if 'opencode' in hosts:
            path = paths['opencode']
            # The native writer produces JSON here. Refuse unfamiliar JSONC rather than damaging it.
            try:
                data = json.loads(path.read_text())
            except json.JSONDecodeError:
                raise SystemExit('OpenCode JSONC comments need a manual disabled=true override; registrations were retained and backed up.')
            for name in ['rea', 'ghidra']:
                data['mcp']['servers'][name]['disabled'] = True
            path.write_text(json.dumps(data, indent=2) + '\n')
        if set(hosts) & {'codex', 'opencode'}:
            print('Use scripts/start-reversing.py to enable REA/Ghidra for a dedicated session.')
    print('Configuration backups:', backups)
