#!/usr/bin/env python3
# SPDX-FileCopyrightText: {{YEAR}} {{PROJECT_NAME}} contributors
# SPDX-License-Identifier: {{LICENSE}}
"""Work under way that touches the same files or the same rows of the inventory (S-018).

Usage:
  scripts/overlap.py [--all] [--main REF]   the branches pushed to origin that change a file
                                            or an inventory row this branch changes too;
                                            --all: every pair of branches

Each open pull request, and each claimed item (item/id), has a branch on
origin, so git alone sees the work under way, in the cloud too, with no
call to the service. A branch counts from where it left main. It reads
the remote branches as the last fetch saw them: `git fetch` first for
the newest. Two branches in one file are not a conflict yet: talk to the
other person, or bring their change in first (sync-with-main).
"""
import argparse
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = ('origin/HEAD', 'origin/main', 'origin/kit-data')


def git(*args):
    done = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, text=True)
    return done.stdout if done.returncode == 0 else ''


def branches(main):
    """The branches pushed to origin that hold work not merged into MAIN; the signal branches of
    absence left out."""
    names = git('for-each-ref', '--format=%(refname:short)', 'refs/remotes/origin').split()
    return [n for n in names if n not in SKIP and n != main and not n.startswith('origin/away/')
            and subprocess.run(['git', '-C', str(ROOT), 'merge-base', '--is-ancestor', n, main]).returncode]


def changes(ref, main):
    """(files, inventory rows) that REF changes since it left MAIN."""
    since = git('merge-base', main, ref).strip()
    if not since:
        return set(), set()
    files = set(filter(None, git('diff', '-z', '--name-only', '--no-renames', since, ref).split('\0')))
    rows = set()
    for path in files:
        if path.startswith('docs/inventory/') and path.endswith('.tsv'):
            old, new = git('show', f'{since}:{path}'), git('show', f'{ref}:{path}')
            rows |= {line.split('\t')[0] for line in set(old.splitlines()) ^ set(new.splitlines())
                     if line and not line.startswith(('#', 'id\t'))}
    # The files git joins by itself (a merge driver in .gitattributes: the records, HISTORY.md)
    # are no overlap: two branches that both add a row merge cleanly.
    joined = {line.split(': ')[0] for line in git('check-attr', 'merge', '--', *sorted(files)).splitlines()
              if not line.endswith((': unspecified', ': unset'))} if files else set()
    return files - joined, rows


def stacked(a, b):
    """Whether one of A and B holds the other: work built on work, not two people in parallel."""
    return any(subprocess.run(['git', '-C', str(ROOT), 'merge-base', '--is-ancestor', x, y]).returncode == 0
               for x, y in ((a, b), (b, a)))


def overlaps(main='origin/main', every=False):
    """[(a, b, files, rows)] of the pairs of branches that touch the same files or inventory rows;
    without EVERY, only the pairs with HEAD."""
    refs = branches(main)
    here, mine = git('rev-parse', 'HEAD').strip(), 'origin/' + git('branch', '--show-current').strip()
    work = {r: changes(r, main) for r in refs if r != mine and git('rev-parse', r).strip() != here}
    pairs = [(a, b) for i, a in enumerate(work) for b in list(work)[i + 1:]] if every else []
    pairs += [('HEAD', b) for b in work]
    work['HEAD'] = changes('HEAD', main)
    out = []
    for a, b in pairs:
        if stacked(a, b):
            continue
        files, rows = work[a][0] & work[b][0], work[a][1] & work[b][1]
        if files or rows:
            out.append((a, b, sorted(files), sorted(rows)))
    return out


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--all', action='store_true')
    p.add_argument('--main', default='origin/main')
    args = p.parse_args(argv)
    found = overlaps(args.main, args.all)
    for a, b, files, rows in found:
        what = ', '.join(files[:5] + [f'row {r}' for r in rows[:5]])
        print(f'{"this branch" if a == "HEAD" else a} and {b}: {what}')
    if not found:
        print('No overlap with the work pushed to origin.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
