#!/usr/bin/env python3
# SPDX-FileCopyrightText: {{YEAR}} {{PROJECT_NAME}} contributors
# SPDX-License-Identifier: {{LICENSE}}
"""Checks the conventions of a pull request: who asked, which agent, the branch, the commits.

Usage: scripts/check-pr.py --branch NAME --base REF --head REF [--body-file FILE]

The description is read from FILE, or from the variable PR_BODY (the CI
passes it there, never on a command line, since anyone who opens a pull
request writes it). It must hold a line `Requested-by: LOGIN`, a member
of docs/team.toml, and a line `Agent: NAME`, the agent and model that
wrote the change or `none`. The branch is lower case letters, digits,
`.`, `_`, `-` and `/`, and not main; each commit between BASE and HEAD,
merges aside, has a subject of 1 to 72 characters. The rules are in
CONTRIBUTING.md.
"""
import argparse
import os
import re
import subprocess
import sys

BRANCH = re.compile(r'[a-z0-9][a-z0-9._/-]*')


def problems(body, branch, subjects, members):
    """What breaks the conventions, as sentences; empty when nothing does."""
    out = []
    asked = re.search(r'^Requested-by:[ \t]*(\S*)[ \t]*$', body, re.M)
    if not asked or not asked[1]:
        out.append('the description has no line "Requested-by: LOGIN"')
    elif asked[1].lstrip('@') not in members:
        out.append(f'Requested-by: {asked[1]} is not a member of docs/team.toml')
    agent = re.search(r'^Agent:[ \t]*(.*?)[ \t]*$', body, re.M)
    if not agent or not agent[1]:
        out.append('the description has no line "Agent: NAME" (the agent and model, or none)')
    if branch in ('main', 'master') or not BRANCH.fullmatch(branch):
        out.append(f'the branch "{branch}" is not lower case letters, digits, ".", "_", "-" and "/", or is main')
    for s in subjects:
        if not s.strip() or len(s) > 72:
            out.append(f'a commit subject is empty or longer than 72 characters: "{s[:80]}"')
    return out


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--branch', required=True)
    p.add_argument('--base', required=True)
    p.add_argument('--head', required=True)
    p.add_argument('--body-file')
    args = p.parse_args(argv)
    try:
        import team   # beside this script
        members = team.handles(team.load())
        body = open(args.body_file, encoding='utf-8').read() if args.body_file else os.environ.get('PR_BODY', '')
        subjects = subprocess.run(['git', 'log', '--no-merges', '--format=%s', f'{args.base}..{args.head}'],
                                  capture_output=True, text=True, check=True).stdout.splitlines()
    except (OSError, ValueError, subprocess.CalledProcessError) as e:
        print(f'check-pr.py: the check could not run: {getattr(e, "stderr", "") or e}', file=sys.stderr)
        return 1
    found = problems(body.replace('\r\n', '\n'), args.branch, subjects, members)
    for f in found:
        print(f'check-pr.py: {f}', file=sys.stderr)
    if not found:
        print('The pull request follows the conventions (CONTRIBUTING.md)')
    return 1 if found else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
