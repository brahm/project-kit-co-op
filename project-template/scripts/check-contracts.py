#!/usr/bin/env python3
# SPDX-FileCopyrightText: {{YEAR}} {{PROJECT_NAME}} contributors
# SPDX-License-Identifier: {{LICENSE}}
"""Checks the contracts of docs/contracts (docs/contracts/README.md).

Usage: scripts/check-contracts.py [--base REF] [--run]

Each folder docs/contracts/NAME/ needs a contract.toml with a `version`
MAJOR.MINOR.PATCH, an `owner` who is a member of docs/team.toml and a
`test`, the command of its contract test. Against the base branch (--base,
else the default branch of origin), a folder whose files changed must
change its version too. --run runs each test from the root of the
repository and fails with its output. No docs/contracts, or an empty one,
passes.
"""
import argparse
import pathlib
import re
import subprocess
import sys
import tomllib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import team                     # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
FOLDER = 'docs/contracts'
VERSION = re.compile(r'\d+\.\d+\.\d+')


def git(*args):
    """The output of a git command at the root, or None when it fails."""
    try:
        done = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    return done.stdout if done.returncode == 0 else None


def problems_of(name, data, members):
    """What is wrong with the contract.toml of NAME, read as DATA."""
    out = []
    if not VERSION.fullmatch(str(data.get('version', ''))):
        out.append(f'{name}: version {data.get("version")!r} is not MAJOR.MINOR.PATCH')
    if members is not None and data.get('owner') not in members:
        out.append(f'{name}: owner {data.get("owner")!r} is not a member of docs/team.toml')
    if not str(data.get('test', '')).strip():
        out.append(f'{name}: no test, the command of its contract test')
    return out


def unbumped(base, contracts):
    """The contracts whose files changed since BASE while their version did not."""
    merge = (git('merge-base', base, 'HEAD') or '').strip()
    if not merge:
        return []
    changed = set((git('diff', '--name-only', merge, '--', FOLDER) or '').split())
    changed |= set((git('ls-files', '--others', '--exclude-standard', '--', FOLDER) or '').split())
    out = []
    for name, data in contracts.items():
        mine = {c for c in changed if c.startswith(f'{FOLDER}/{name}/')}
        if not mine:
            continue
        before = git('show', f'{merge}:{FOLDER}/{name}/contract.toml')
        if before is None:
            continue                       # a new contract
        try:
            was = tomllib.loads(before)
        except tomllib.TOMLDecodeError:
            continue
        old = was.get('version')
        # Who owns or uses the contract is not the contract: a handover changes no version.
        people = lambda d: {k: v for k, v in d.items() if k not in ('owner', 'consumers')}
        if mine == {f'{FOLDER}/{name}/contract.toml'} and people(was) == people(data):
            continue
        if old == data.get('version'):
            out.append(f'{name}: its files changed and its version is still {old}: '
                       'raise it (docs/contracts/README.md)')
    return out


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--base')
    ap.add_argument('--run', action='store_true')
    args = ap.parse_args(argv)
    root = ROOT / FOLDER
    folders = sorted(p for p in root.iterdir() if p.is_dir()) if root.is_dir() else []
    try:
        members = set(team.handles(team.load()))
    except ValueError:
        members = None                     # team.py check reports a broken team
    problems, contracts = [], {}
    for folder in folders:
        path = folder / 'contract.toml'
        if not path.exists():
            problems.append(f'{folder.name}: no contract.toml')
            continue
        try:
            contracts[folder.name] = tomllib.loads(path.read_text(encoding='utf-8'))
        except tomllib.TOMLDecodeError as e:
            problems.append(f'{folder.name}: contract.toml: {e}')
            continue
        problems += problems_of(folder.name, contracts[folder.name], members)
    base = args.base or (git('symbolic-ref', '--short', 'refs/remotes/origin/HEAD') or 'origin/main').strip()
    if contracts and git('rev-parse', '--verify', '--quiet', base + '^{commit}'):
        problems += unbumped(base, contracts)
    if args.run:
        for name, data in contracts.items():
            if not str(data.get('test', '')).strip():
                continue
            # The command comes from the repository, as every other step of the CI does.
            done = subprocess.run(str(data['test']), shell=True, cwd=ROOT, capture_output=True, text=True)
            if done.returncode:
                problems.append(f'{name}: its test failed ({data["test"]}):\n'
                                + (done.stdout + done.stderr).strip()[-2000:])
    for p in problems:
        print(f'check-contracts.py: {p}', file=sys.stderr)
    if problems:
        return 1
    print(f'{len(contracts)} contract{"" if len(contracts) == 1 else "s"}: current'
          + (', tests pass' if args.run and contracts else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
