#!/usr/bin/env python3
# SPDX-FileCopyrightText: {{YEAR}} {{PROJECT_NAME}} contributors
# SPDX-License-Identifier: {{LICENSE}}
"""The one place where the kit's scripts talk to the repository service.

Usage:
  scripts/forge.py [--repo OWNER/NAME] repo             the repository of this folder
  scripts/forge.py login                                the login the service's CLI is signed in as
  scripts/forge.py [--repo R] prs                       the pull requests changed last, as JSON
  scripts/forge.py [--repo R] approvals PR              who approves pull request PR now
  scripts/forge.py [--repo R] approve PR [--commit SHA] approve pull request PR as this login, at SHA
  scripts/forge.py [--repo R] review PR                 post standard input on PR as a review that
                                                        only comments
  scripts/forge.py [--repo R] failures SHA              the checks that failed in the pull request
                                                        merged as SHA, one TSV row each
  scripts/forge.py [--repo R] secret NAME [--set]       exit 0 if the secret exists;
                                                        --set saves standard input as its value
  scripts/forge.py [--repo R] protect NAME --check C... [--approvals N] [--team]
                                                        write the protection of the default branch;
                                                        --team: up to date with it, and no bypass

The other scripts import it (`prs`, `ci_comments`, `approvals`, `comment`,
`opened`, `open_prs`, `merged`, `files`, `label`, `agent`) or run it
(`setup-github.sh`), and none of them runs the service's CLI itself. A
secret goes from standard input to the CLI through a pipe, never on a
command line. `protect` prints `created` or `updated`; when the service
refuses it exits 1 with the service's message, which the caller reads.
"""
import argparse
import datetime
import json
import re
import subprocess
import sys

# The GitHub backend, through its CLI, is the only one so far: the GitLab
# and Gitea backends of the Co-op kit's plan add theirs, and the choice of
# one by the remote.
CLI = 'gh'
CI_ACCOUNT = 'github-actions[bot]'
GITHUB_ACTIONS = 15368                  # the id of the GitHub Actions app
# https://github.com/OWNER/NAME(.git) or git@github.com:OWNER/NAME(.git), the forms of a GitHub remote.
REMOTE = re.compile(r'github\.com[:/]([A-Za-z0-9-]+/[A-Za-z0-9._-]+?)(?:\.git)?/?$')


class ForgeError(RuntimeError):
    """The service or its CLI refused or did not answer; the message is the service's."""


def _run(args, stdin=None, timeout=60):
    try:
        done = subprocess.run([CLI, *args], input=stdin, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.SubprocessError) as e:
        raise ForgeError(f'{CLI} did not run: {e}') from e
    if done.returncode:
        raise ForgeError((done.stderr or done.stdout).strip() or f'{CLI} failed')
    return done.stdout


def repo_here():
    """The owner/name of the repository of the current folder: its origin remote, else the CLI."""
    # The remote answers without the service; `gh repo view` needs its GraphQL API (B-044).
    try:
        url = subprocess.run(['git', 'remote', 'get-url', 'origin'], capture_output=True, text=True).stdout.strip()
    except OSError:
        url = ''                    # no git: the CLI may still know
    found = REMOTE.search(url)
    if found:
        return found.group(1)
    out = _run(['repo', 'view', '--json', 'nameWithOwner', '-q', '.nameWithOwner']).strip()
    if not out:
        raise ForgeError('no repository found here; give it with --repo owner/name')
    return out


def login():
    """The login the service's CLI is signed in as."""
    return _run(['api', 'user', '--jq', '.login']).strip()


def prs(repo, count=10):
    """The pull requests changed most recently, newest first: number, title, state, date, url."""
    out = json.loads(_run(['api', '-X', 'GET', 'search/issues', '-f', f'q=repo:{repo} is:pr',
                           '-f', 'sort=updated', '-f', 'order=desc', '-f', f'per_page={count}']))
    rows = []
    for it in out['items']:
        merged = (it.get('pull_request') or {}).get('merged_at')
        rows.append({'number': it['number'], 'title': it['title'], 'state': 'merged' if merged else it['state'],
                     'date': (merged or it['updated_at'])[:10], 'url': it['html_url']})
    return rows


def ci_comments(repo, pr, marker):
    """The bodies of the comments the CI's own account left on pull request PR that start with MARKER."""
    # Only that account counts: anyone can write a comment that looks like the CI's.
    jq = f'.[] | select(.user.login == "{CI_ACCOUNT}" and (.body | startswith({json.dumps(marker)}))) | .body'
    return _run(['api', f'repos/{repo}/issues/{int(pr)}/comments', '--paginate', '--jq', jq])


def comment(repo, pr, marker, body, create=True):
    """Updates the CI's own comment on PR that starts with MARKER to MARKER and BODY, or posts it;
    with CREATE false, only updates. 'created', 'updated' or ''."""
    jq = (f'.[] | select(.user.login == "{CI_ACCOUNT}" and (.body | startswith({json.dumps(marker)}))) | .id')
    found = _run(['api', f'repos/{repo}/issues/{int(pr)}/comments', '--paginate', '--jq', jq]).split()
    text = json.dumps({'body': f'{marker}\n{body}'})
    if found:
        _run(['api', '-X', 'PATCH', f'repos/{repo}/issues/comments/{int(found[0])}', '--input', '-'], stdin=text)
        return 'updated'
    if not create:
        return ''
    _run(['api', '-X', 'POST', f'repos/{repo}/issues/{int(pr)}/comments', '--input', '-'], stdin=text)
    return 'created'


def draft(repo, head, base, title, body, ready=False):
    """Opens a draft pull request of HEAD into BASE, or one ready for review with READY; its address."""
    text = json.dumps({'head': head, 'base': base, 'title': title, 'body': body, 'draft': not ready})
    return _run(['api', '-X', 'POST', f'repos/{repo}/pulls', '--input', '-', '--jq', '.html_url'], stdin=text).strip()


def approve(repo, pr, commit=None):
    """Approves pull request PR as the login of the CLI; the service refuses the author's own. With
    COMMIT, the approval is of that commit, the one the person saw, and is refused when the pull
    request moved since: an approval of an older commit still counts for its head on the service."""
    if commit:
        head = _run(['api', f'repos/{repo}/pulls/{int(pr)}', '--jq', '.head.sha']).strip()
        if head != commit:
            raise ForgeError(f'#{int(pr)} has new commits since the page showed it ({head[:12]}): look at them first')
    _run(['api', '-X', 'POST', f'repos/{repo}/pulls/{int(pr)}/reviews', '-f', 'event=APPROVE',
          *(['-f', f'commit_id={commit}'] if commit else [])])


def review(repo, pr, body):
    """Posts BODY on pull request PR as one review that comments: it neither approves nor asks for
    changes, which stay a person's act (review-peer-change)."""
    text = json.dumps({'event': 'COMMENT', 'body': body})
    _run(['api', '-X', 'POST', f'repos/{repo}/pulls/{int(pr)}/reviews', '--input', '-'], stdin=text)


def opened(repo, pr, known=None):
    """The date pull request PR was last opened for review, YYYY-MM-DD: created, or later reopened or
    taken out of draft, so that an old draft is not late on the day it asks (B-036); today while it is
    a draft, which waits for nobody (S3 audit). KNOWN, a row of open_prs, saves asking for the pull
    request itself."""
    if known:
        draft, created = str(known['draft']).lower(), known['opened']
    else:
        draft, created = _run(['api', f'repos/{repo}/pulls/{int(pr)}', '--jq', r'"\(.draft) \(.created_at)"']).split()
    if draft == 'true':
        return datetime.date.today().isoformat()
    events = _run(['api', f'repos/{repo}/issues/{int(pr)}/events', '--paginate', '--jq',
                   '.[] | select(.event == "ready_for_review" or .event == "reopened") | .created_at']).split()
    return max([created, *events])[:10]


def agent(repo, pr):
    """The agent the description of pull request PR names in its `Agent:` line (CONTRIBUTING.md), or ''."""
    body = _run(['api', f'repos/{repo}/pulls/{int(pr)}', '--jq', '.body // ""'])
    found = re.search(r'^Agent:[ \t]*(\S.*?)\s*$', body, re.M)
    return found[1][:60] if found else ''


def merged(repo, since):
    """The pull requests merged since the day SINCE (YYYY-MM-DD), in one search, newest first: number,
    title, created and merged (times), and agent (the `Agent:` line of the description, or '')."""
    jq = '.items[] | {number, title, created: .created_at, merged: .pull_request.merged_at, body: (.body // "")}'
    out = _run(['api', '-X', 'GET', 'search/issues', '-f', f'q=repo:{repo} is:pr is:merged merged:>={since}',
                '-f', 'per_page=100', '--paginate', '--jq', jq])
    rows = []
    for line in out.splitlines():
        if line.strip():
            row = json.loads(line)
            found = re.search(r'^Agent:[ \t]*(\S.*?)\s*$', row.pop('body') or '', re.M)
            rows.append({**row, 'agent': found[1][:60] if found else ''})
    return rows


def failures(repo, sha, most=50):
    """The pull request merged as commit SHA: (number, agent, the names of the checks that failed on
    any of its first MOST commits), or None when SHA merged no pull request. A check that failed and
    then passed counts: what repeats is the mistake, not the last state (S-061)."""
    found = _run(['api', f'repos/{repo}/commits/{sha}/pulls', '--jq',
                  '[.[] | select(.merged_at != null)][0] | select(. != null) | {number, body: (.body // "")}'])
    if not found.strip():
        return None
    pr = json.loads(found)
    agent_line = re.search(r'^Agent:[ \t]*(\S.*?)\s*$', pr['body'], re.M)
    commits = _run(['api', f'repos/{repo}/pulls/{int(pr["number"])}/commits', '--paginate', '--jq', '.[].sha']).split()
    names = set()
    for commit in commits[:most]:
        names |= set(_run(['api', f'repos/{repo}/commits/{commit}/check-runs', '--paginate', '--jq',
                           '.check_runs[] | select(.conclusion == "failure") | .name']).splitlines())
    return pr['number'], (agent_line[1][:60].replace('\t', ' ') if agent_line else ''), sorted(n for n in names if n.strip())


def open_prs(repo, base):
    """The open pull requests into the branch BASE: number, title, url (its page on the service),
    author, opened (YYYY-MM-DD), draft, head (the name of its branch), sha (its last commit) and own
    (that branch is in this repository, not in a fork)."""
    jq = ('.[] | {number, title, url: .html_url, author: .user.login, opened: .created_at[:10], draft, '
          'head: .head.ref, sha: .head.sha, own: (.head.repo.full_name == .base.repo.full_name)}')
    out = _run(['api', '-X', 'GET', f'repos/{repo}/pulls', '-f', 'state=open', '-f', f'base={base}',
                '-f', 'per_page=100', '--paginate', '--jq', jq])
    return [json.loads(line) for line in out.splitlines() if line.strip()]


def files(repo, pr):
    """The paths pull request PR changes."""
    out = _run(['api', f'repos/{repo}/pulls/{int(pr)}/files', '--paginate', '--jq', '.[].filename'])
    return [line for line in out.splitlines() if line]


def label(repo, pr, name, on=True):
    """Puts the label NAME on pull request PR, or takes it off; the service creates a label it lacks."""
    if on:
        _run(['api', '-X', 'POST', f'repos/{repo}/issues/{int(pr)}/labels', '-f', f'labels[]={name}'])
    elif name in _run(['api', f'repos/{repo}/issues/{int(pr)}/labels', '--jq', '.[].name']).splitlines():
        _run(['api', '-X', 'DELETE', f'repos/{repo}/issues/{int(pr)}/labels/{name}'])


def approved(reviews):
    """The logins whose latest review approves, from reviews in the order they were given."""
    state = {}
    for r in reviews:
        # A comment leaves the earlier verdict standing; a request for changes or a dismissal ends an approval.
        if r.get('state') in ('APPROVED', 'CHANGES_REQUESTED', 'DISMISSED'):
            state[(r.get('user') or {}).get('login')] = r['state']
    return sorted(login for login, s in state.items() if login and s == 'APPROVED')


def approvals(repo, pr):
    """Who approves pull request PR now."""
    out = _run(['api', f'repos/{repo}/pulls/{int(pr)}/reviews', '--paginate', '--jq', '.[]'])
    return approved(json.loads(line) for line in out.splitlines() if line.strip())


def has_secret(repo, name):
    return any(line.split('\t')[0] == name for line in _run(['secret', 'list', '--repo', repo]).splitlines())


def set_secret(repo, name, value):
    _run(['secret', 'set', name, '--repo', repo], stdin=value)


def ruleset(name, checks, approvals_needed=0, team=False):
    """The protection of the default branch, as a GitHub ruleset. TEAM, two collaborators or more:
    the branch must be up to date with it, nobody bypasses the approval of another person, and that
    approval stands in for the code owner's."""
    return {
        'name': name,
        'target': 'branch',
        'enforcement': 'active',
        'conditions': {'ref_name': {'include': ['~DEFAULT_BRANCH'], 'exclude': []}},
        # Alone, the owner cannot approve their own pull request: the admins
        # may merge one that waits for them, through the pull request only.
        'bypass_actors': [] if team else [{'actor_id': 5, 'actor_type': 'RepositoryRole', 'bypass_mode': 'pull_request'}],
        'rules': [
            {'type': 'deletion'},
            {'type': 'non_fast_forward'},
            {'type': 'pull_request', 'parameters': {
                'required_approving_review_count': approvals_needed,
                # .github/ and the review's judge wait for their owner. In a team
                # the deputy is their second owner (D-049): otherwise a pull
                # request could rewrite the workflow of its own Agreement check.
                'require_code_owner_review': True,
                # In a team, an approval holds for the commits it saw: a later
                # push asks for it again, so main only takes what was agreed.
                'dismiss_stale_reviews_on_push': team,
                'require_last_push_approval': team,
                'required_review_thread_resolution': False}},
            {'type': 'required_status_checks', 'parameters': {
                'strict_required_status_checks_policy': team,
                # Only GitHub Actions satisfies them: a status of the same name
                # that anyone with write access posts does not.
                'required_status_checks': [{'context': c, 'integration_id': GITHUB_ACTIONS} for c in checks]}},
        ],
    }


DATA_RULESET = 'coop-kit: kit-data'


def data_ruleset(org=True):
    """The protection of the branch kit-data, which the record job of checks.yml writes. ORG, a
    repository of an organization: only GitHub Actions, and the admins who push it once after
    records.py migrate, change it. GitHub takes an app as a bypass only there, so a personal
    repository gets what needs no bypass: nobody deletes or rewrites the branch, and a commit
    someone adds stays in its history."""
    return {
        'name': DATA_RULESET,
        'target': 'branch',
        'enforcement': 'active',
        'conditions': {'ref_name': {'include': ['refs/heads/kit-data'], 'exclude': []}},
        'bypass_actors': [{'actor_id': GITHUB_ACTIONS, 'actor_type': 'Integration', 'bypass_mode': 'always'},
                          {'actor_id': 5, 'actor_type': 'RepositoryRole', 'bypass_mode': 'always'}] if org else [],
        'rules': ([{'type': 'creation'}, {'type': 'update'}] if org else [])
                 + [{'type': 'deletion'}, {'type': 'non_fast_forward'}],
    }


def save(repo, body):
    """Writes the ruleset BODY, found by its name; 'created' or 'updated'."""
    found = _run(['api', f'repos/{repo}/rulesets?includes_parents=false',
                  '--jq', f'.[] | select(.name == {json.dumps(body["name"])}) | .id']).split()
    if found:
        _run(['api', '-X', 'PUT', f'repos/{repo}/rulesets/{int(found[0])}', '--input', '-'], stdin=json.dumps(body))
        return 'updated'
    _run(['api', '-X', 'POST', f'repos/{repo}/rulesets', '--input', '-'], stdin=json.dumps(body))
    return 'created'


def protect(repo, name, checks, approvals_needed=0, team=False):
    """Writes the protection NAME of the default branch and the one of kit-data; what happened
    to the first ('created' or 'updated'), and a note when only the second was refused (B-041)."""
    action = save(repo, ruleset(name, checks, approvals_needed, team))
    try:
        save(repo, data_ruleset(_run(['api', f'repos/{repo}', '--jq', '.owner.type']).strip() == 'Organization'))
    except ForgeError as e:
        return f'{action}; kit-data not protected: {e}'
    return action


def commit_id(text):
    """TEXT when it is the full id of a commit, for argparse."""
    if not re.fullmatch(r'[0-9a-f]{40}', text):
        raise argparse.ArgumentTypeError(f'{text[:50]!r} is not the full id of a commit')
    return text


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--repo')
    sub = p.add_subparsers(dest='cmd', required=True)
    sub.add_parser('repo')
    sub.add_parser('login')
    sub.add_parser('prs')
    a = sub.add_parser('approvals')
    a.add_argument('pr', type=int)
    v = sub.add_parser('approve')
    v.add_argument('pr', type=int)
    v.add_argument('--commit', type=commit_id)
    sub.add_parser('review').add_argument('pr', type=int)
    sub.add_parser('failures').add_argument('sha')
    s = sub.add_parser('secret')
    s.add_argument('name')
    s.add_argument('--set', action='store_true')
    r = sub.add_parser('protect')
    r.add_argument('name')
    r.add_argument('--check', action='append', default=[])
    r.add_argument('--approvals', type=int, default=0)
    r.add_argument('--team', action='store_true')
    args = p.parse_args(argv)
    try:
        if args.cmd == 'login':
            print(login())
            return 0
        repo = args.repo or repo_here()
        if args.cmd == 'repo':
            print(repo)
        elif args.cmd == 'prs':
            print(json.dumps(prs(repo), indent=1))
        elif args.cmd == 'approvals':
            print('\n'.join(approvals(repo, args.pr)))
        elif args.cmd == 'approve':
            approve(repo, args.pr, args.commit)
            print(f'#{args.pr} approved')
        elif args.cmd == 'failures':
            found = failures(repo, args.sha)
            today = datetime.date.today().isoformat()
            # One row per check that failed: date, pull request, agent, check (failures.tsv of kit-data).
            for name in (found[2] if found else []):
                print('\t'.join([today, str(found[0]), found[1] or '-', name.replace('\t', ' ')]))
        elif args.cmd == 'review':
            body = sys.stdin.read()
            if not body.strip():
                print('forge.py: the review is empty; give it on standard input', file=sys.stderr)
                return 1
            review(repo, args.pr, body)
            print(f'The review is on #{args.pr}')
        elif args.cmd == 'secret' and args.set:
            set_secret(repo, args.name, sys.stdin.read())
        elif args.cmd == 'secret':
            return 0 if has_secret(repo, args.name) else 1
        else:
            print(protect(repo, args.name, args.check, args.approvals, args.team))
    except ForgeError as e:
        print(f'forge.py: {e}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
