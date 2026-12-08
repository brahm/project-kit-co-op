#!/usr/bin/env python3
# SPDX-FileCopyrightText: {{YEAR}} {{PROJECT_NAME}} contributors
# SPDX-License-Identifier: {{LICENSE}}
"""The decision log: one page per decision in docs/decisions/, and docs/decisions.md as their index.

Usage:
  scripts/decisions.py index           writes the tables of docs/decisions.md from the pages
  scripts/decisions.py index --check   exit 1 when the tables lag behind the pages

A page is docs/decisions/D-nnn.md: a title `# D-nnn: words`, a table of
one row with its date, status, who proposed it and its pull request,
then `**Decision.**`, `**Why.**`, `**What followed.**` and
`**Consequences.**`. Two people add two pages, which never conflict;
the index is the one file both change, and it is generated again after
a merge. What docs/decisions.md says above "## Current" is kept.
"""

import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ROOT / 'docs' / 'decisions'
INDEX = ROOT / 'docs' / 'decisions.md'
HEAD = '| Id | Date | Decision | Status |\n| --- | --- | --- | --- |\n'
META = re.compile(r'^\| (?!Date |---)(.+?) \| (.+?) \| (.+?) \| (.+?) \|$', re.M)
DECISION = re.compile(r'^\*\*Decision\.\*\*\s*(.+?)(?:\n\s*\n|\Z)', re.M | re.S)


def parse(path):
    """{'id', 'date', 'status', 'decision'} of a page, or a ValueError naming what is missing."""
    text = path.read_text(encoding='utf-8')
    meta, decision = META.search(text), DECISION.search(text)
    if not meta or not decision:
        raise ValueError(f'{path.relative_to(ROOT)}: no row of date, status, proposed by and pull request, '
                         'or no **Decision.** paragraph')
    one_line = ' '.join(decision[1].split()).replace('|', '\\|')
    return {'id': path.stem, 'date': meta[1].strip(), 'status': meta[2].strip(), 'decision': one_line}


def pages():
    found = sorted(PAGES.glob('D-[0-9][0-9][0-9]*.md'), key=lambda p: int(p.stem.split('-')[1]), reverse=True)
    return [parse(p) for p in found]


def index_text(current_text, decisions):
    """docs/decisions.md with its tables written from DECISIONS, newest first, and its intro kept."""
    intro = current_text.split('\n## Current\n')[0].rstrip('\n') + '\n'
    row = lambda d: f"| {d['id']} | {d['date']} | {d['decision']} | {d['status']} |\n"
    current = [d for d in decisions if not d['status'].startswith('Replaced')]
    replaced = [d for d in decisions if d['status'].startswith('Replaced')]
    return (intro + '\n## Current\n\n' + HEAD + ''.join(map(row, current))
            + '\n## Replaced\n\n' + HEAD + ''.join(map(row, replaced)))


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    sub.add_parser('index').add_argument('--check', action='store_true')
    args = p.parse_args(argv)
    if not PAGES.is_dir():
        # A project from before the pages: its table is the log, and writing it from no page would erase it.
        print('docs/decisions/ does not exist: the decisions are still kept in the table of docs/decisions.md')
        return 0 if args.check else 1
    try:
        decisions = pages()
    except ValueError as e:
        print(f'decisions.py: {e}', file=sys.stderr)
        return 1
    old = INDEX.read_text(encoding='utf-8') if INDEX.exists() else '# Decision log\n'
    new = index_text(old, decisions)
    if args.check:
        if new != old:
            print('docs/decisions.md lags behind docs/decisions/: run python3 scripts/decisions.py index',
                  file=sys.stderr)
            return 1
        print(f'docs/decisions.md indexes the {len(decisions)} decisions of docs/decisions/')
    elif new != old:
        INDEX.write_text(new, encoding='utf-8')
        print(f'docs/decisions.md written: {len(decisions)} decisions')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
