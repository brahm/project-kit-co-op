#!/usr/bin/env bash
# Turns on, for this project's GitLab project, what its CI (.gitlab-ci.yml)
# needs, so that nobody has to click through the settings (S-054):
#
#   1. COOP_KIT_TOKEN, the token the CI comments and records with: a new
#      project access token where the plan has them (GitLab.com: Premium),
#      else the token of an account you choose, typed without being shown;
#   2. CLAUDE_CODE_OAUTH_TOKEN, the token of the owner's Claude plan, made
#      by `claude setup-token`, for the automatic review;
#   3. the protection: main takes no push, a merge request is merged once
#      its pipeline passed and its threads are resolved; from two members
#      of docs/team.toml on, only up to date with main, and with one
#      approval where the plan has approval rules (it says when it has not);
#      kit-data, the dashboard's history, cannot be deleted or rewritten;
#   4. with --ci-project GROUP/NAME, the CI read from .gitlab-ci.yml in that
#      project, which only the leader can change, so that a merge request
#      cannot rewrite its own checks: on the Free plan, the guard of a team;
#   5. the weekday pipeline that publishes the dashboard on GitLab Pages.
#
# Usage: scripts/setup-gitlab.sh [--repo group/name] [--ci-project GROUP/NAME]
#            [--replace-token] [--no-token] [--no-rules] [--dir DIR] [--dry-run]
#
# Run it on your computer, at the root of the project, with glab signed in
# as a maintainer. It can be run again at any time: a secret that exists is
# kept unless --replace-token is given, and the protection is written again.
# The secrets are masked variables of the environment coop-kit, which only
# the jobs that run the target branch's scripts declare (.gitlab-ci.yml).

set -euo pipefail

DIR=$(dirname "$0")/.. REPO= KEEPER= REPLACE=0 TOKEN_STEP=1 RULES_STEP=1 DRY=0
while [ $# -gt 0 ]; do
    case "$1" in
        --repo) REPO=$2; shift 2 ;;
        --ci-project) KEEPER=$2; shift 2 ;;
        --replace-token) REPLACE=1; shift ;;
        --no-token) TOKEN_STEP=0; shift ;;
        --no-rules) RULES_STEP=0; shift ;;
        --dir) DIR=$2; shift 2 ;;
        --dry-run) DRY=1; shift ;;
        -h|--help) sed -n '2,27p' "$0"; exit 0 ;;
        *) echo "unknown option: $1" >&2; exit 2 ;;
    esac
done
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$DIR"
# The kit's own copy, beside this script: the tokens pass through it, never through a project's.
FORGE=(python3 "$HERE/forge.py")
say() { printf '%s\n' "$*"; }
die() { printf 'setup-gitlab.sh: %s\n' "$*" >&2; exit 1; }
interactive() { [ -t 0 ] && [ "$DRY" = 0 ]; }

[ -f docs/team.toml ] && [ -f .gitlab-ci.yml ] \
    || die 'this project has no docs/team.toml or .gitlab-ci.yml: update the kit of this project first (update-from-template)'
[ "$("${FORGE[@]}" service)" = gitlab ] \
    || die 'this project is not on GitLab: its remote is not on gitlab.com or a gitlab.* host; set service = "gitlab" in docs/team.toml'
command -v glab >/dev/null || die 'the GitLab CLI is not installed: https://gitlab.com/gitlab-org/cli (then run: glab auth login)'
glab auth status >/dev/null 2>&1 || die 'the GitLab CLI is not signed in: run glab auth login'
if [ -z "$REPO" ]; then
    REPO=$("${FORGE[@]}" repo 2>/dev/null) || die 'no GitLab project found here; give it with --repo group/name'
fi
[[ "$REPO" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*(/[A-Za-z0-9._-]+)+$ ]] || die "--repo \"$REPO\" is not group/name"
[ -z "$KEEPER" ] || [[ "$KEEPER" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*(/[A-Za-z0-9._-]+)+$ ]] || die "--ci-project \"$KEEPER\" is not group/name"
say "Project: $REPO"

# 1. The CI's own token.
ci_token_step() {
    if [ "$REPLACE" = 0 ] && "${FORGE[@]}" --repo "$REPO" secret COOP_KIT_TOKEN 2>/dev/null; then
        say 'Secret COOP_KIT_TOKEN: already set, kept (--replace-token to replace it).'
        return
    fi
    if [ "$DRY" = 1 ]; then say 'would: save the secret COOP_KIT_TOKEN'; return; fi
    local out account
    if out=$("${FORGE[@]}" --repo "$REPO" ci-token 2>&1); then
        say "Secret COOP_KIT_TOKEN: a project access token of $out, for a year; then run this script with --replace-token."
        return
    fi
    say "GitLab gave no project access token ($out)."
    say '  On GitLab.com they need a paid plan. The CI can use the token of an account instead: an account'
    say '  made for the CI, with the Developer role in this project and no other, whose comments are'
    say '  the ones the scripts trust. Not yours: a pipeline could then do anything you can.'
    say '  Make a personal access token of it with the scopes api and write_repository.'
    local token=${COOP_KIT_TOKEN:-}
    if [ -z "$token" ] && interactive; then
        read -r -s -p 'Paste the token (it is not shown; empty to skip): ' token || token=
        say ''
    fi
    token=$(printf '%s' "$token" | tr -d '[:space:]')
    if [ -z "$token" ]; then
        say 'Secret COOP_KIT_TOKEN: skipped. The CI cannot comment nor record until it is set.'
        return
    fi
    account=$(printf '%s' "$token" | "${FORGE[@]}" --repo "$REPO" ci-token --set) || die 'GitLab refused the token'
    say "Secret COOP_KIT_TOKEN: saved, as $account."
    say "  Add  ci_account = \"$account\"  to docs/team.toml in a merge request: the comments of that"
    say '  account are then the CI'\''s for the scripts.'
}

# 2. The token of the owner's Claude plan (review-token.sh).
# shellcheck source=review-token.sh
. "$HERE/review-token.sh"

# 3. The protection, by the size of the team (D-017).
rules_step() {
    local args=() size team=''
    if ! size=$(python3 -I -c 'import pathlib, sys; sys.path.insert(0, sys.argv[1]); import team
print(len(team.load(pathlib.Path(sys.argv[2]))["member"]))' "$HERE" "$PWD/docs/team.toml" 2>&1); then
        say "Protection: not saved, the team is not known: $size"
        return
    fi
    if [ "$size" -ge 2 ]; then
        args+=(--approvals 1 --team)
        team=", up to date with main, and with the approval of another person ($size members in docs/team.toml)"
    fi
    if [ "$DRY" = 1 ]; then say "would: protect main: no push, the pipeline passes, the threads resolved$team"; return; fi
    local out
    out=$("${FORGE[@]}" --repo "$REPO" protect 'coop-kit: main' "${args[@]}" 2>&1) \
        || { say "Protection: GitLab refused it: $out"; return; }
    say "Protection of main: ${out%%;*}. No push; a merge request is merged once its pipeline passed and its threads are resolved$team."
    case $out in
        *'approvals not required'*) say '  GitLab requires no approval on this plan: the Agreement job holds the merge instead.' ;;
    esac
    case $out in
        *'kit-data not protected'*) say "  The branch kit-data is not protected:${out#*kit-data not protected:}" ;;
        *) say '  The branch kit-data, the history of the dashboard, cannot be deleted or rewritten.' ;;
    esac
}

# 4. The CI file kept where a merge request cannot change it.
keeper_step() {
    if [ -z "$KEEPER" ]; then
        if [ "$(python3 -I -c 'import pathlib, sys; sys.path.insert(0, sys.argv[1]); import team
print(len(team.load(pathlib.Path(sys.argv[2]))["member"]))' "$HERE" "$PWD/docs/team.toml" 2>/dev/null || echo 1)" -ge 2 ]; then
            say 'Note: a merge request runs its own .gitlab-ci.yml, which can read COOP_KIT_TOKEN and the Claude'
            say '  token. Keep it in a project only the leader changes: run this script again with'
            say '  --ci-project GROUP/NAME (docs/kit.md, "GitLab").'
        fi
        return
    fi
    if [ "$DRY" = 1 ]; then say "would: read the CI from .gitlab-ci.yml@$KEEPER"; return; fi
    local out
    out=$("${FORGE[@]}" --repo "$REPO" ci-project "$KEEPER" 2>&1) || die "GitLab refused the CI project: $out"
    say "CI: read from .gitlab-ci.yml@$KEEPER ($out there). Change that copy when this project's changes."
}

schedule_step() {
    if [ "$DRY" = 1 ]; then say 'would: schedule the dashboard on weekdays'; return; fi
    local out
    out=$("${FORGE[@]}" --repo "$REPO" schedule 2>&1) && say "Schedule of the dashboard, weekdays at 09:17 UTC: $out." \
        || say "Schedule of the dashboard: GitLab refused it: $out"
}

if [ "$TOKEN_STEP" = 1 ]; then ci_token_step; token_step; fi
[ "$RULES_STEP" = 0 ] || rules_step
keeper_step
schedule_step
say 'Done.'
