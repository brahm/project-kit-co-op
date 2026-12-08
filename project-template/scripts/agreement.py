#!/usr/bin/env python3
# SPDX-FileCopyrightText: {{YEAR}} {{PROJECT_NAME}} contributors
# SPDX-License-Identifier: {{LICENSE}}
"""The classes of a change, and whether the team agreed to it (docs/team.toml, [agreement]).

Usage:
  scripts/agreement.py classes --base REF [--head REF]     the classes of the change, one a line
  scripts/agreement.py check --base REF --head REF --author LOGIN
                             (--pr N [--repo OWNER/NAME] | --approved A,B)
                                                           whether the approvals hold for each class

A change is classed by what its diff against the base touches, never by
what its author declares:

  scope          a row that enters or leaves the inventory, a changed scope
                 or phase column, a new row of the scope ledger, docs/goals.md
  decision       a new decision that is not assumed, or a changed status
  assumed        a new decision whose status says assumed
  plan           docs/roadmap.md, the phases and the forecast of the dashboard
  architecture   docs/architecture.md, docs/contracts/
  rules          the rules, skills and hooks of the agents, scripts/, the CI,
                 docs/team.toml, docs/review.toml
  review_account the field paid_by of docs/team.toml
  dependency     a manifest of dependencies (package.json, pyproject.toml...)

The status of one's own rows, notes of the Second Brain and lessons wait
for nobody. `check` reads the policy from the team file of the folder it
runs in: the CI runs it from a checkout of the base branch, so that a
pull request cannot change its own ruler. With one member every policy
holds and nothing is asked of the service.
"""
import argparse
import csv
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import decisions  # noqa: E402
import forge      # noqa: E402
import team as teams  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
RULES = ('AGENTS.md', 'CLAUDE.md', 'GEMINI.md', '.claude/', '.github/', '.opencodereview/', 'scripts/',
         'docs/team.toml', 'docs/review.toml')
PLAN = ('docs/roadmap.md', 'docs/dashboard/phases.tsv', 'docs/dashboard/forecast.tsv')
ARCHITECTURE = ('docs/architecture.md', 'docs/contracts/')
MANIFESTS = {'package.json', 'pyproject.toml', 'requirements.txt', 'Pipfile', 'Cargo.toml', 'go.mod', 'Gemfile',
             'pom.xml', 'build.gradle', 'build.gradle.kts', 'composer.json', 'pubspec.yaml', 'mix.exs'}
PAID_BY = re.compile(r'^\s*paid_by\s*=.*$', re.M)


def git(*args):
    done = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, text=True)
    if done.returncode:
        sys.exit(f'agreement.py: git {" ".join(args)}: {done.stderr.strip()}')
    return done.stdout


def show(ref, path):
    """The text of PATH at REF, or '' where it does not exist."""
    done = subprocess.run(['git', '-C', str(ROOT), 'show', f'{ref}:{path}'], capture_output=True, text=True)
    return done.stdout if done.returncode == 0 else ''


def rows(text):
    """The rows of a TSV text by their first column, comments left out."""
    lines = [line for line in text.splitlines() if line and not line.startswith('#')]
    return {r[next(iter(r))]: r for r in csv.DictReader(lines, delimiter='\t', quoting=csv.QUOTE_NONE)} if lines else {}


def status(text):
    meta = decisions.META.search(text)
    return meta[2].strip() if meta else ''


def classes(base, head):
    """The classes of the change from the merge base of BASE to HEAD, sorted."""
    since = git('merge-base', base, head).strip()
    found = set()
    # -z: a name with a quote or a line break comes as it is, not quoted out of every prefix.
    for path in filter(None, git('diff', '-z', '--name-only', '--no-renames', since, head).split('\0')):
        old, new = (lambda p: show(since, p)), (lambda p: show(head, p))
        if path.startswith('docs/inventory/') and path.endswith('.tsv'):
            a, b = rows(old(path)), rows(new(path))
            if a.keys() != b.keys() or any(a[k].get(c) != b[k].get(c) for k in a for c in ('scope', 'phase')):
                found.add('scope')
        elif path == 'docs/dashboard/scope.tsv':
            if rows(new(path)).keys() - rows(old(path)).keys():
                found.add('scope')
        elif path == 'docs/goals.md':
            found.add('scope')
        elif re.fullmatch(r'docs/decisions/D-\d{3,}\.md', path):
            before, after = old(path), new(path)
            if after and not before:
                found.add('assumed' if 'assumed' in status(after).lower() else 'decision')
            elif status(after) != status(before):          # changed, replaced or deleted
                found.add('decision')
        elif path in PLAN:
            found.add('plan')
        elif path.startswith(ARCHITECTURE):
            found.add('architecture')
        elif path.startswith(RULES):
            found.add('rules')
            if path == 'docs/team.toml' and PAID_BY.findall(old(path)) != PAID_BY.findall(new(path)):
                found.add('review_account')
        if path.rsplit('/', 1)[-1] in MANIFESTS:
            found.add('dependency')
    return sorted(found)


def verdicts(team, found, author, approved):
    """[(class, holds, who must agree)] for each class found."""
    policy = team['agreement']
    return [(c, teams.holds(team, policy[c], author, approved), teams.describe(team, policy[c], author)) for c in found]


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    for name in ('classes', 'check'):
        s = sub.add_parser(name)
        s.add_argument('--base', required=True)
        s.add_argument('--head', default='HEAD')
        if name == 'check':
            s.add_argument('--author', required=True)
            s.add_argument('--pr', type=int)
            s.add_argument('--repo')
            s.add_argument('--approved')
    args = p.parse_args(argv)
    found = classes(args.base, args.head)
    if args.cmd == 'classes':
        print('\n'.join(found))
        return 0
    team = teams.load()
    if not found:
        print('No class of this change needs agreement.')
        return 0
    if args.approved is not None:
        approved = [h for h in args.approved.split(',') if h]
    elif len(teams.handles(team)) < 2:
        approved = []          # alone, every policy holds: nothing to ask the service
    elif args.pr:
        approved = forge.approvals(args.repo or forge.repo_here(), args.pr)
    else:
        sys.exit('agreement.py check: give --pr N or --approved A,B')
    missing = 0
    for c, ok, who in verdicts(team, found, args.author, approved):
        print(f'{"ok " if ok else "MISSING"} {c}: {who}')
        missing += not ok
    if missing:
        print(f'{missing} class(es) wait for agreement: the approval of the pull request on the service gives it.')
    return 1 if missing else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
