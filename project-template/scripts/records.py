#!/usr/bin/env python3
# SPDX-FileCopyrightText: {{YEAR}} {{PROJECT_NAME}} contributors
# SPDX-License-Identifier: {{LICENSE}}
"""Joins the record TSVs row by row when git merges two branches.

Usage:
  scripts/records.py install               makes git use `merge` for the files that
                                           .gitattributes marks merge=records, in this clone
  scripts/records.py merge BASE OURS THEIRS
                                           the merge driver git runs: writes the joined
                                           file to OURS; exit 1 when a row conflicts

`merge=union` kept the lines of both sides, so a row that both branches
changed came out twice, and a row one side deleted came back. This
driver joins by row: a row is known by its first column (its id), or by
the whole line in a ledger whose first column is a date. For each row,
a change made on one side only is taken; the same change on both is
taken once; two different changes of the same row are a conflict, shown
between git's markers. The rows of OURS keep their order and the new
rows of THEIRS follow. When the headers differ or a key repeats, git's
own line merge does the work.

git keeps the driver in its configuration, which a clone does not carry,
so `install` runs whenever scripts/status.py does (at the start of every
session). It copies this file into the git directory and runs the copy,
so that a branch being merged cannot change the code that merges it.
"""

import pathlib
import shlex
import shutil
import subprocess
import sys

DRIVER = 'records'
COPY = 'records-merge.py'


def git(*args, cwd=None):
    return subprocess.run(['git', *args], cwd=cwd, capture_output=True, text=True)


def install(root=None, quiet=False):
    """Copies the driver into the git directory of ROOT and sets it in the clone's config.

    Returns False when ROOT is not a git work tree; never raises on a git failure.
    """
    root = pathlib.Path(root or pathlib.Path(__file__).resolve().parent.parent)
    found = git('rev-parse', '--git-common-dir', cwd=root)
    if found.returncode != 0:
        return False
    target = (root / found.stdout.strip()).resolve() / COPY
    me = pathlib.Path(__file__).resolve()
    if me != target and (not target.exists() or target.read_bytes() != me.read_bytes()):
        shutil.copyfile(me, target)
    command = f'python3 -I {shlex.quote(str(target))} merge %O %A %B'
    if git('config', f'merge.{DRIVER}.driver', cwd=root).stdout.strip() != command:
        git('config', f'merge.{DRIVER}.name', 'the record TSVs, joined row by row', cwd=root)
        git('config', f'merge.{DRIVER}.driver', command, cwd=root)
        if not quiet:
            print(f'git now joins the record TSVs of this clone with {target}')
    return True


def split(text):
    """(preamble, header, rows) of a TSV whose comments come before its header; None without a header."""
    lines = text.splitlines()
    for n, line in enumerate(lines):
        if line.strip() and not line.startswith('#'):
            return lines[:n], line, [x for x in lines[n + 1:] if x.strip()]
    return None


def keyed(header, rows):
    """{key: row} in order, or None when a key repeats."""
    by_line = header.split('\t', 1)[0] == 'date'
    out = {}
    for row in rows:
        key = row if by_line else row.split('\t', 1)[0]
        if key in out:
            return None
        out[key] = row
    return out


def join(base, ours, theirs):
    """The joined text and whether a row conflicts, or None when the three cannot be joined by row."""
    parts = [split(t) for t in (base, ours, theirs)]
    if None in parts[1:] or parts[1][1] != parts[2][1] or (parts[0] and parts[0][1] != parts[1][1]):
        return None
    o = keyed(parts[0][1], parts[0][2]) if parts[0] else {}
    a, b = keyed(parts[1][1], parts[1][2]), keyed(parts[2][1], parts[2][2])
    if None in (o, a, b):
        return None
    out, conflict = [], False
    for key in [*a, *(k for k in b if k not in a)]:
        old, mine, other = o.get(key), a.get(key), b.get(key)
        if mine == other or other == old:
            row = mine
        elif mine == old:
            row = other
        else:
            conflict = True
            out += ['<<<<<<< ours', *([mine] if mine else []), '=======', *([other] if other else []),
                    '>>>>>>> theirs']
            continue
        if row is not None:
            out.append(row)
    # The comments above the header (the licence lines): theirs when only they changed them.
    preamble = parts[2][0] if parts[0] and parts[1][0] == parts[0][0] else parts[1][0]
    return '\n'.join([*preamble, parts[1][1], *out]) + '\n', conflict


def merge(base, ours, theirs):
    texts = [pathlib.Path(p).read_text(encoding='utf-8') for p in (base, ours, theirs)]
    joined = join(*texts)
    if joined is None:
        done = subprocess.run(['git', 'merge-file', '-L', 'ours', '-L', 'base', '-L', 'theirs', ours, base, theirs])
        return 1 if done.returncode else 0
    text, conflict = joined
    pathlib.Path(ours).write_text(text, encoding='utf-8')
    return 1 if conflict else 0


def main(argv):
    if argv[:1] == ['install'] and len(argv) == 1:
        if not install():
            sys.exit('records.py: this is not a git work tree')
    elif argv[:1] == ['merge'] and len(argv) == 4:
        sys.exit(merge(*argv[1:]))
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
