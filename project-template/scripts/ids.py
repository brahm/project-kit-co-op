#!/usr/bin/env python3
# SPDX-FileCopyrightText: {{YEAR}} {{PROJECT_NAME}} contributors
# SPDX-License-Identifier: {{LICENSE}}
"""The ids of the records (D-, B-, L- and the inventory's own) across the branches of the team.

Usage:
  scripts/ids.py next PREFIX [--fetch]     the next free id: one above the highest of this
                                           working tree, main and every branch pushed to origin
  scripts/ids.py check [--fetch]           ids this branch added that main or another pushed
                                           branch added too; exit 1 when there is one
  scripts/ids.py renumber OLD NEW          gives NEW to the row OLD and to every citation of
                                           it in the records, before main is taken in

Two people who add a decision at the same time both see the same last id
on main. `next` also looks at the branches pushed to origin, which hold
the open pull requests; `--fetch` brings them first. What it cannot see
(a branch not pushed yet) `check` finds later, and `renumber` fixes on
the branch that is not merged yet. After a merge, check-docs.py still
refuses an id used twice.
"""

import argparse
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
# The register of each prefix; any other prefix is an id of the inventory.
REGISTERS = {'D': ['docs/decisions.md', 'docs/decisions'], 'B': ['docs/backlog/deferred.tsv'],
             'L': ['docs/lessons.md']}
INVENTORY = ['docs/inventory']
# The records where an id is cited, for renumber.
CITING = ['docs', 'HISTORY.md', 'changes']
MAIN = 'origin/main'


def git(*args, check=True):
    return subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, text=True, check=check).stdout


def registers(prefix):
    return REGISTERS.get(prefix, INVENTORY)


def read(ref, paths):
    """{file name: text} of the files under PATHS, at REF or in the working tree (ref None)."""
    out = {}
    if ref is None:
        for p in paths:
            path = ROOT / p
            for f in ([path] if path.is_file() else sorted(path.rglob('*')) if path.is_dir() else []):
                if f.is_file():
                    out[str(f.relative_to(ROOT))] = f.read_text(encoding='utf-8', errors='replace')
        return out
    for name in git('ls-tree', '-r', '--name-only', ref, '--', *paths, check=False).splitlines():
        out[name] = git('show', f'{ref}:{name}', check=False)
    return out


def ids(prefix, ref=None):
    """The ids of PREFIX that start a row of its register (a table row, a TSV row or a file name)."""
    row = re.compile(rf'^(?:\| )?({re.escape(prefix)}-\d{{3,}})(?:\t| \|)', re.M)
    name = re.compile(rf'(?:^|/)({re.escape(prefix)}-\d{{3,}})\b[^/]*$')
    found = set()
    for path, text in read(ref, registers(prefix)).items():
        found.update(row.findall(text))
        found.update(name.findall(path))
    return found


def refs():
    """The branches pushed to origin, main among them."""
    names = git('for-each-ref', '--format=%(refname:short)', 'refs/remotes/origin', check=False).split()
    return [n for n in names if n not in ('origin/HEAD', 'origin')]


def number(i):
    return int(i.split('-')[1])


def next_id(prefix):
    taken = ids(prefix).union(*(ids(prefix, r) for r in refs()))
    return f'{prefix}-{max(map(number, taken), default=0) + 1:03d}'


def prefixes():
    """D, B, L and the prefixes the inventory uses."""
    inv = {i.split('-')[0] for path, text in read(None, INVENTORY).items()
           for i in re.findall(r'^([A-Z]+-\d{3,})\t', text, re.M)}
    return sorted(set(REGISTERS) | inv)


def collisions():
    """(id, branch) for each id this branch added that another branch added too, since they parted."""
    here = git('rev-parse', '--abbrev-ref', 'HEAD', check=False).strip()
    base = git('merge-base', 'HEAD', MAIN, check=False).strip()
    out = []
    for prefix in prefixes():
        before = ids(prefix, base) if base else set()
        mine = ids(prefix) - before
        if not mine:
            continue
        for r in refs():
            if r == f'origin/{here}':
                continue
            # From where this branch and R parted: a branch stacked on R shares R's new ids (B-029).
            parted = git('merge-base', 'HEAD', r, check=False).strip()
            shared = ids(prefix, parted) if parted and parted != base else before
            out += [(i, r) for i in sorted((mine - shared) & (ids(prefix, r) - shared))]
    return out


def renumber(old, new):
    """Writes NEW for OLD in every record of this working tree; the names of the files changed."""
    prefix = old.split('-')[0]
    if new.split('-')[0] != prefix or not re.fullmatch(r'[A-Z]+-\d{3,}', new):
        raise ValueError(f'{new} is not an id of the prefix {prefix}')
    rows = [path for path, text in read(None, registers(prefix)).items()
            for _ in re.finditer(rf'^(?:\| )?{re.escape(old)}(?:\t| \|)', text, re.M)]
    files = [p for p in read(None, registers(prefix)) if re.search(rf'(?:^|/){re.escape(old)}\b[^/]*$', p)]
    if not rows and not files:
        raise ValueError(f'{old} is not in {", ".join(registers(prefix))}')
    # A decision is a page and a row of its index: twice means two rows, or two pages.
    if len(rows) > 1 or len(files) > 1:
        raise ValueError(f'{old} is there twice: main is already in this branch, so its citations of '
                         f'{old} cannot be told from yours. Renumber before taking main (git merge --abort)')
    taken = ids(prefix).union(*(ids(prefix, r) for r in refs()))
    if new in taken:
        raise ValueError(f'{new} is taken; ids.py next {prefix} gives a free one')
    word = re.compile(rf'\b{re.escape(old)}\b')
    tracked = set(git('ls-files', '--', *CITING).splitlines())
    changed = []
    for name in sorted(tracked):
        path = ROOT / name
        if not path.is_file() or path.is_symlink():     # a link may lead out of the repository (B-032)
            continue
        try:
            text = path.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            text = ''   # an image or another binary file cites nothing
        if word.search(text):
            path.write_text(word.sub(new, text), encoding='utf-8')
            changed.append(name)
        if word.search(path.name):
            git('mv', name, str(path.with_name(word.sub(new, path.name)).relative_to(ROOT)))
            changed.append(f'{name} -> {word.sub(new, path.name)}')
    return changed


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    n = sub.add_parser('next')
    n.add_argument('prefix', type=lambda s: s.rstrip('-').upper())
    n.add_argument('--fetch', action='store_true')
    c = sub.add_parser('check')
    c.add_argument('--fetch', action='store_true')
    r = sub.add_parser('renumber')
    r.add_argument('old')
    r.add_argument('new')
    args = p.parse_args(argv)
    if getattr(args, 'fetch', False):
        subprocess.run(['git', '-C', str(ROOT), 'fetch', '-q', 'origin'], check=False)
    if args.cmd == 'next':
        print(next_id(args.prefix))
    elif args.cmd == 'check':
        found = collisions()
        for i, r in found:
            prefix = i.split('-')[0]
            print(f'{i} is also new on {r}: give yours another, '
                  f'python3 scripts/ids.py renumber {i} $(python3 scripts/ids.py next {prefix})')
        if found:
            return 1
        print('No id of this branch is taken elsewhere')
    else:
        try:
            changed = renumber(args.old, args.new)
        except ValueError as e:
            print(f'ids.py: {e}', file=sys.stderr)
            return 1
        print(f'{args.old} is now {args.new} in: ' + ', '.join(changed))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
