#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Start a reversing session with REA/Ghidra enabled, preserving normal defaults."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import shutil
import sys
import tempfile


def load_jsonc(text):
    """Remove comments/trailing commas while preserving quoted URLs and escapes."""
    chars = list(text)
    quoted = False
    escaped = False
    i = 0
    while i < len(chars):
        c = chars[i]
        if quoted:
            if escaped:
                escaped = False
            elif c == '\\':
                escaped = True
            elif c == '"':
                quoted = False
        elif c == '"':
            quoted = True
        elif c == '/' and i + 1 < len(chars) and chars[i + 1] in ['/', '*']:
            block = chars[i + 1] == '*'
            chars[i] = chars[i + 1] = ' '
            i += 2
            while i < len(chars):
                if block and ''.join(chars[i:i + 2]) == '*/':
                    chars[i:i + 2] = [' ', ' ']
                    i += 1
                    break
                if not block and chars[i] in '\r\n':
                    break
                if chars[i] not in '\r\n':
                    chars[i] = ' '
                i += 1
            if block and i >= len(chars):
                raise ValueError('Unterminated JSONC comment')
            continue
        i += 1
    quoted = escaped = False
    for i, c in enumerate(chars):
        if quoted:
            if escaped:
                escaped = False
            elif c == '\\':
                escaped = True
            elif c == '"':
                quoted = False
        elif c == '"':
            quoted = True
        elif c == ',':
            j = i + 1
            while j < len(chars) and chars[j].isspace():
                j += 1
            if j < len(chars) and chars[j] in '}]':
                chars[i] = ' '
    return json.loads(''.join(chars))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    invoked = Path(sys.argv[0]).name
    default_host = 'opencode' if invoked == 'opencode-reverse' else ('codex' if invoked == 'codex-reverse' or shutil.which('codex') else 'opencode')
    p.add_argument('--host', default=default_host, choices=['codex', 'opencode'])
    a, arguments = p.parse_known_args()
    arguments = arguments[1:] if arguments[:1] == ['--'] else arguments
    env = dict(os.environ)
    select_persona = invoked == 'reverse-engineer'
    if a.host == 'codex':
        command = ['codex']
        if select_persona:
            command += ['-p', 'engineering-reverse-engineer']
        # The installed CLI has no dedicated MCP-enable flag. These two supported
        # overrides compose with any user-selected profile without changing its role.
        command += ['--config', 'mcp_servers.rea.enabled=true', '--config', 'mcp_servers.ghidra.enabled=true', *arguments]
        os.execvpe('codex', command, env)
        return 0
    source = Path(env.get('OPENCODE_CONFIG_DIR', str(Path(env.get('XDG_CONFIG_HOME', str(Path.home() / '.config'))) / 'opencode')))
    if not source.is_dir():
        raise SystemExit('OpenCode configuration directory not found: ' + str(source))
    # This version's standalone path does not apply CONFIG_CONTENT reliably. Fork
    # only global config documents; link supporting files so relative references work.
    with tempfile.TemporaryDirectory(prefix='engineering-opencode-reversing-') as directory:
        target = Path(directory)
        documents = {file.name: load_jsonc(file.read_text()) for file in source.iterdir() if file.name in ['opencode.json', 'opencode.jsonc']}
        if not documents:
            raise SystemExit('OpenCode global configuration file not found')
        registered = {name for data in documents.values() for name in data.get('mcp', {}).get('servers', {})}
        missing = {'rea', 'ghidra'} - registered
        if missing:
            raise SystemExit('Register these servers in the OpenCode global config first: ' + ', '.join(sorted(missing)))
        for file in source.iterdir():
            if file.name in documents:
                data = documents[file.name]
                if select_persona:
                    data['default_agent'] = 'reverse-engineer'
                servers = data.setdefault('mcp', {}).setdefault('servers', {})
                for name in ['rea', 'ghidra']:
                    servers.setdefault(name, {})['disabled'] = False
                (target / file.name).write_text(json.dumps(data, indent=2) + '\n')
            else:
                (target / file.name).symlink_to(file.resolve(), target_is_directory=file.is_dir())
        env['OPENCODE_CONFIG_DIR'] = directory
        return subprocess.call(['opencode', '--standalone', *arguments], env=env)


if __name__ == '__main__':
    raise SystemExit(main())
