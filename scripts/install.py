#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Install directory skills with explicit, reversible conflict handling."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]


def arguments():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--host', action='append', choices=['codex', 'opencode', 'omp', 'claude', 'all'], required=True)
    p.add_argument('--bundle', action='append', default=[])
    p.add_argument('--skill', action='append', default=[])
    p.add_argument('--forge', choices=['both', 'github', 'gitlab', 'none'], default='both', help='Select GitHub/GitLab workflow skills; both by default. Existing installs are retained.')
    p.add_argument('--conflict', choices=['skip', 'replace', 'error'], default='skip')
    p.add_argument('--dry-run', action='store_true')
    p.add_argument('--json', action='store_true', help='Print the complete installation plan')
    p.add_argument('--profiles', action='store_true', help='Also install native OpenCode/Codex agents and Codex selectable profiles')
    p.add_argument('--home', type=Path, default=Path.home(), help='Alternate home for testing or staged installs')
    return p.parse_args()


def roots(home):
    return {
        'codex': Path(os.environ.get('CODEX_HOME', str(home / '.codex'))) / 'skills',
        'opencode': Path(os.environ.get('XDG_CONFIG_HOME', str(home / '.config'))) / 'opencode/skills',
        'omp': Path(os.environ.get('PI_CODING_AGENT_DIR', str(home / '.omp/agent'))) / 'skills',
        'claude': Path(os.environ.get('CLAUDE_CONFIG_DIR', str(home / '.claude'))) / 'skills',
    }


def exists(path):
    return path.exists() or path.is_symlink()


def claude_view(source, home):
    """Promote our single-line Claude metadata only for the native installer."""
    text = (source / 'SKILL.md').read_text()
    header, body = text.split('\n---\n', 1)
    lines = header.splitlines()
    fields = [line[len('  claude-'):] for line in lines if line.startswith('  claude-')]
    if not fields:
        return None
    for field in fields:
        key, value = field.split(': ', 1)
        if key not in {'argument-hint', 'effort', 'disable-model-invocation', 'user-invocable'}:
            raise ValueError(f'Unsupported Claude field in {source}: {key}')
        if key in {'disable-model-invocation', 'user-invocable'}:
            value = json.loads(value)
            if value not in ('true', 'false'):
                raise ValueError(f'Invalid boolean for {key}')
        lines.append(f'{key}: {value}')
    rendered = '\n'.join(lines) + '\n---\n' + body
    resources = sorted(p for p in source.iterdir() if p.name != 'SKILL.md')
    # Separate revisions keep the previous installation restorable.
    identity = json.dumps([str(source), rendered, [p.name for p in resources]])
    revision = hashlib.sha256(identity.encode()).hexdigest()[:20]
    view = home / '.local/state/engineering-skills/claude' / revision / source.name
    return view, rendered, resources


def prepare_view(view, rendered, resources):
    if view.exists():
        if (view / 'SKILL.md').read_text() != rendered or any(
                (view / p.name).resolve() != p.resolve() for p in resources):
            raise ValueError(f'Changed generated Claude directory: {view}')
        return
    view.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=view.parent) as temp:
        stage = Path(temp) / view.name
        stage.mkdir()
        (stage / 'SKILL.md').write_text(rendered)
        for p in resources:
            (stage / p.name).symlink_to(p, target_is_directory=p.is_dir())
        stage.rename(view)


def main():
    args = arguments()
    destinations = roots(args.home.expanduser().resolve())
    hosts = list(destinations) if 'all' in args.host else list(dict.fromkeys(args.host))
    manifest = json.loads((ROOT / 'skills-manifest.json').read_text())['skills']
    bundles = {e['plugin'] for e in manifest}
    names = {e['name'] for e in manifest}
    unknown = (set(args.bundle) - bundles) | (set(args.skill) - names)
    if unknown:
        raise ValueError('Unknown selections: ' + ', '.join(sorted(unknown)))
    selected = [e for e in manifest if (not args.bundle and not args.skill) or e['plugin'] in args.bundle or e['name'] in args.skill]
    forge_bundles = {'github-workflows': 'github', 'gitlab-workflows': 'gitlab'}
    allowed = {'github', 'gitlab'} if args.forge == 'both' else ({args.forge} if args.forge != 'none' else set())
    excluded = [e for e in selected if e['plugin'] in forge_bundles and forge_bundles[e['plugin']] not in allowed]
    explicit_conflicts = [e['name'] for e in excluded if e['name'] in args.skill or e['plugin'] in args.bundle]
    if explicit_conflicts:
        raise ValueError('--forge conflicts with explicit selections: ' + ', '.join(explicit_conflicts))
    selected = [e for e in selected if e not in excluded]
    plan = []
    views = {}
    for host in hosts:
        for e in selected:
            # This imported Workflow/Task integration is not portable yet.
            if e.get('runtime') == 'claude-workflow' and host != 'claude':
                continue
            source = ROOT / e['path']
            if host == 'claude':
                view = claude_view(source, args.home.resolve())
                if view:
                    views[e['name']] = view
                    source = view[0]
            plan.append({'host': host, 'kind': 'skill', 'name': e['name'], 'source': str(source), 'destination': str(destinations[host] / e['name'])})
    if args.profiles:
        supported = set(hosts) & {'opencode', 'codex'}
        if not supported:
            raise ValueError('--profiles currently supports Codex and OpenCode')
        if 'opencode' in supported:
            for p in sorted((ROOT / 'profiles/current/agents').glob('*.md')):
                plan.append({'host': 'opencode', 'kind': 'profile', 'name': p.stem, 'source': str(p), 'destination': str(destinations['opencode'].parent / 'agents' / p.name)})
        if 'codex' in supported:
            for p in sorted((ROOT / 'profiles/codex/agents').glob('*.toml')):
                plan.append({'host': 'codex', 'kind': 'agent', 'name': p.stem, 'source': str(p), 'destination': str(destinations['codex'].parent / 'agents' / p.name)})
            for p in sorted((ROOT / 'profiles/codex/primary').glob('*.config.toml')):
                plan.append({'host': 'codex', 'kind': 'profile', 'name': p.stem, 'source': str(p), 'destination': str(destinations['codex'].parent / p.name)})
        commands = ['reverse-engineer', 'reverse-tools']
        commands += ['codex-reverse'] if 'codex' in supported else []
        commands += ['opencode-reverse'] if 'opencode' in supported else []
        for name in commands:
            plan.append({'host': 'shared', 'kind': 'command', 'name': name, 'source': str(ROOT / 'scripts/start-reversing.py'), 'destination': str(args.home / '.local/bin' / name)})
    for item in plan:
        target, source = Path(item['destination']), Path(item['source'])
        if target.is_symlink() and target.resolve() == source.resolve():
            item['action'] = 'unchanged'
        elif exists(target):
            item['action'] = args.conflict
        else:
            item['action'] = 'install'
    # Preflight the entire request before making any changes.
    if any(e['action'] == 'error' for e in plan):
        print(json.dumps([e for e in plan if e['action'] == 'error'], indent=2), file=sys.stderr)
        return 1
    backup_root = args.home / '.local/state/engineering-skills/backups' / datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
    changes = []
    try:
        for item in plan:
            if not args.dry_run and item['host'] == 'claude' and item['name'] in views and item['action'] != 'skip':
                prepare_view(*views[item['name']])
            if args.dry_run or item['action'] not in ['install', 'replace']:
                continue
            target, source = Path(item['destination']), Path(item['source'])
            backup = None
            if item['action'] == 'replace':
                backup = backup_root / item['host'] / item['kind'] / target.name
                backup.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(target), str(backup))
                item['backup'] = str(backup)
            changes.append((target, backup))
            target.parent.mkdir(parents=True, exist_ok=True)
            target.symlink_to(source, target_is_directory=source.is_dir())
    except Exception:
        for target, backup in reversed(changes):
            if target.is_symlink():
                target.unlink()
            if backup is not None and exists(backup):
                shutil.move(str(backup), str(target))
        raise
    if changes:
        backup_root.mkdir(parents=True, exist_ok=True)
        (backup_root / 'install.json').write_text(json.dumps(plan, indent=2) + '\n')
    counts = {}
    for item in plan:
        counts[item['action']] = counts.get(item['action'], 0) + 1
    if args.json:
        print(json.dumps(plan, indent=2))
    else:
        print(('Plan: ' if args.dry_run else 'Result: ') + ', '.join(f'{k}={v}' for k, v in sorted(counts.items())))
        for item in plan:
            if item['action'] in ['skip', 'replace']:
                print(f"{item['action']}: {item['host']} {item['name']} ({item['destination']})")
        if changes:
            print('Installation record: ' + str(backup_root / 'install.json'))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, OSError) as error:
        print(str(error), file=sys.stderr)
        sys.exit(1)
