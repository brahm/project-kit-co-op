#!/usr/bin/env python3
# SPDX-FileCopyrightText: {{YEAR}} {{PROJECT_NAME}} contributors
# SPDX-License-Identifier: {{LICENSE}}
"""Joins the record TSVs row by row when git merges two branches, and converts older records.

Usage:
  scripts/records.py install               makes git use `merge` for the files that
                                           .gitattributes marks merge=records, in this clone
  scripts/records.py merge BASE OURS THEIRS
                                           the merge driver git runs: writes the joined
                                           file to OURS; exit 1 when a row conflicts
  scripts/records.py migrate               converts, once, the records of a project made with
                                           an older kit (the original Project Kit 1.22.0 or
                                           newer) to the formats of this one

`merge=union` kept the lines of both sides, so a row that both branches
changed came out twice, and a row one side deleted came back. This
driver joins by row: a row is known by its first column (its id), or by
the whole line in a ledger whose first column is a date. For each row,
a change made on one side only is taken; the same change on both is
taken once; two different changes of the same row are a conflict, shown
between git's markers. The rows of OURS keep their order and the new
rows of THEIRS follow. When the headers differ or a key repeats, git's
own line merge does the work.

`migrate` does each of its steps only when it is still to do, and says
what it did: the new columns of the inventory, the backlog and the scope
ledger, filled with `-`; one page per decision in docs/decisions/, from
the table of docs/decisions.md and the section "Decisions, with their
reasons" of the project log, which it then removes but for a subsection
that names no decision; the sessions file moved to the leader's file;
and the files of the dashboard's history committed to a local branch
kit-data, to push, and taken off docs/.

git keeps the driver in its configuration, which a clone does not carry,
so `install` runs whenever scripts/status.py does (at the start of every
session). It copies this file into the git directory and runs the copy,
so that a branch being merged cannot change the code that merges it.
"""

import pathlib
import re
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
    lines = re.split(r'\r?\n', text)    # not splitlines: a cell may hold any other line break (B-032)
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
    # The comments above the header (the licence lines): theirs when only they changed them; when
    # both did, differently, git's merge of the text shows it (B-032).
    if parts[0] and parts[0][0] not in (parts[1][0], parts[2][0]) and parts[1][0] != parts[2][0]:
        return None
    preamble = parts[2][0] if parts[0] and parts[1][0] == parts[0][0] else parts[1][0]
    return '\n'.join([*preamble, parts[1][1], *out]) + '\n', conflict


def merge(base, ours, theirs):
    try:
        joined = join(*(pathlib.Path(p).read_text(encoding='utf-8') for p in (base, ours, theirs)))
    except UnicodeDecodeError:      # not text this driver reads: git's merge of the lines (B-032)
        joined = None
    if joined is None:
        done = subprocess.run(['git', 'merge-file', '-L', 'ours', '-L', 'base', '-L', 'theirs', ours, base, theirs])
        return 1 if done.returncode else 0
    text, conflict = joined
    pathlib.Path(ours).write_text(text, encoding='utf-8')
    return 1 if conflict else 0


ROOT = pathlib.Path(__file__).resolve().parent.parent
RECORDED = ['history.tsv', 'snapshot.tsv', 'changes.tsv']


def add_columns(path, after, names):
    """Inserts the columns NAMES after the column AFTER of the TSV at PATH, filled with `-`.
    Returns True when it did, False when the file has them already or does not exist."""
    if not path.exists():
        return False
    parts = split(path.read_text(encoding='utf-8'))
    if parts is None:
        return False
    preamble, header, rows = parts
    cols = header.split('\t')
    if names[0] in cols:
        return False
    at = cols.index(after) + 1
    widen = lambda cells, new: '\t'.join(cells[:at] + new + cells[at:])
    lines = [*preamble, widen(cols, names), *(widen(r.split('\t'), ['-'] * len(names)) for r in rows)]
    path.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return True


def decision_ids(heading):
    """The ids a heading of the log names before its colon: "D-004 to D-007" names four."""
    names = heading.split(':')[0]
    ids = set(re.findall(r'D-\d{3,}', names))
    for a, b in re.findall(r'D-(\d{3,}) to D-(\d{3,})', names):
        ids |= {f'D-{n:0{len(a)}d}' for n in range(int(a), int(b) + 1)}
    return ids


ROW = re.compile(r'^\|\s*(D-\d{3,})\s*\|\s*(\S+)\s*\|\s*(.+?)\s*\|\s*([^|]+?)\s*\|\s*$', re.M)


def decision_pages(index, log, have=()):
    """({id: text of its page}, the log without the sections it took) from the rows of the old
    decisions.md whose id is not in have, and the section of the log "Decisions, with their
    reasons". A subsection stays in the log unless every decision it names got its page here."""
    part = re.search(r'^## Decisions, with their reasons.*?$(.*?)(?=^## |\Z)', log, re.M | re.S)
    found = list(re.finditer(r'^### (.+?)\n(.*?)(?=^### |\Z)', part[1] if part else '', re.M | re.S))
    sections = {}
    for m in found:
        ids = decision_ids(m[1])
        for d in ids:
            title = re.sub(r'\s*\([^)]*\)\s*$', '', m[1].split(':', 1)[-1]).strip()
            sections[d] = (title, m[2].strip(), len(ids) == 1)
    pages = {}
    for row in ROW.finditer(index):
        did, date, decision, status = row[1], row[2], row[3].replace('\\|', '|'), row[4]
        if did in have:
            continue
        title, body, alone = sections.get(did, ('', '', True))
        title = title or ' '.join(decision.split()[:8])
        if alone and '**Decision.**' in body:
            text = body
        else:              # the row says this decision; a section shared with others follows it whole
            text = f'**Decision.** {decision}' + (f'\n\nFrom the project log:\n\n{body}' if body else '')
        pages[did] = (f'# {did}: {title}\n\n| Date | Status | Proposed by | Pull request |\n'
                      f'| --- | --- | --- | --- |\n| {date} | {status} | - | - |\n\n{text}\n')
    if part:
        kept = [m[0] for m in found if not decision_ids(m[1]) or not decision_ids(m[1]) <= pages.keys()]
        heading = log[part.start():part.start(1)]
        log = log[:part.start()] + (heading + '\n\n' + ''.join(kept) if kept else '') + log[part.end():]
    return pages, log


def migrate():
    folder, index, log = ROOT / 'docs/decisions', ROOT / 'docs/decisions.md', ROOT / 'docs/project-log.md'
    text = index.read_text(encoding='utf-8') if index.exists() else ''
    # A row the pattern misses would lose its decision when index rewrites the table: stop before.
    odd = [line for line in text.splitlines() if re.match(r'\|\s*D-\d', line) and not ROW.fullmatch(line)]
    if odd:
        sys.exit('records.py migrate: these rows of docs/decisions.md are not "| id | date | decision | '
                 'status |"; fix them and run it again:\n' + '\n'.join(odd))
    done = []
    for path in sorted((ROOT / 'docs' / 'inventory').glob('*.tsv')):
        if add_columns(path, 'phase', ['owner', 'depends']):
            done.append(f'{path.relative_to(ROOT)}: the columns owner and depends')
    if add_columns(ROOT / 'docs/backlog/deferred.tsv', 'to_phase', ['owner']):
        done.append('docs/backlog/deferred.tsv: the column owner')
    scope = ROOT / 'docs/dashboard/scope.tsv'
    if add_columns(scope, 'items', ['change']):
        add_columns(scope, 'by', ['branch'])
        done.append('docs/dashboard/scope.tsv: the columns change and branch')

    old = ROOT / 'docs/dashboard/sessions.tsv'
    if old.exists():
        found = re.search(r'^leader\s*=\s*"([A-Za-z0-9-]+)"', (ROOT / 'docs/team.toml').read_text(encoding='utf-8'),
                          re.M) if (ROOT / 'docs/team.toml').exists() else None
        new = ROOT / 'docs/dashboard/sessions' / f'{found[1] if found else "unknown"}.tsv'
        if not new.exists():
            new.parent.mkdir(exist_ok=True)
            old.rename(new)
            done.append(f'docs/dashboard/sessions.tsv moved to {new.relative_to(ROOT)}')

    if text:
        log_text = log.read_text(encoding='utf-8') if log.exists() else ''
        have = {p.stem for p in folder.glob('D-*.md')}
        pages, log_text = decision_pages(text, log_text, have)
        if pages and (folder.is_symlink() or log.is_symlink()):
            sys.exit('records.py: docs/decisions or the project log is a link; nothing is written through it')
        if pages:
            folder.mkdir(exist_ok=True)
            for did, page in pages.items():
                (folder / f'{did}.md').write_text(page, encoding='utf-8')
            if log.exists():
                log.write_text(log_text, encoding='utf-8')
            subprocess.run([sys.executable, str(ROOT / 'scripts/decisions.py'), 'index'], check=True,
                           capture_output=True)
            done.append(f'docs/decisions/: {len(pages)} pages, from docs/decisions.md and the project log')

    here = ROOT / 'docs/dashboard'
    files = [n for n in RECORDED if (here / n).exists()]
    has_branch = any(git('rev-parse', '--verify', '--quiet', ref, cwd=ROOT).returncode == 0
                     for ref in ('refs/heads/kit-data', 'refs/remotes/origin/kit-data'))
    if files and not has_branch:
        blobs = [git('hash-object', '-w', str(here / n), cwd=ROOT).stdout.strip() for n in files]
        tree = subprocess.run(['git', 'mktree'], cwd=ROOT, capture_output=True, text=True, check=True,
                              input=''.join(f'100644 blob {b}\t{n}\n' for b, n in zip(blobs, files))).stdout.strip()
        commit = git('commit-tree', tree, '-m', 'The history of the dashboard, moved from docs/dashboard',
                     cwd=ROOT).stdout.strip()
        if commit and git('update-ref', 'refs/heads/kit-data', commit, cwd=ROOT).returncode == 0:
            for n in files:
                (here / n).unlink()
            done.append(f'{", ".join(files)}: committed to the branch kit-data and taken off docs/dashboard; '
                        'an admin pushes it with git push origin kit-data before this change merges')
    print('\n'.join(done) if done else 'Nothing to convert: the records are in the formats of this kit')


def main(argv):
    if argv[:1] == ['install'] and len(argv) == 1:
        if not install():
            sys.exit('records.py: this is not a git work tree')
    elif argv == ['migrate']:
        migrate()
    elif argv[:1] == ['merge'] and len(argv) == 4:
        sys.exit(merge(*argv[1:]))
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
