# S-048: the service layer, `scripts/forge.py`

## Goal

The scripts of a project made from the kit talk to the repository
service through one file, so that GitLab and Gitea (S-054, S-055) add a
backend instead of a new set of calls in every script. S0 delivers the
layer with the GitHub backend, and the operations the scripts and the
next items of S0 need.

## Acceptance criteria

- AC-1. `forge.py` is the only file of the template's `scripts/` that
  runs `gh`, except the sign-in step of `setup-github.sh` (`gh auth
  status`, `gh auth login`), which belongs to the GitHub CLI itself. The
  example script of the skill `write-setup-wizard` is a model for the
  project's own wizards, not a script of the kit, and keeps its call.
- AC-2. `forge.py repo` prints the `owner/name` of the repository of
  the current folder, and fails with a message that names `--repo` when
  there is none.
- AC-3. `forge.py prs` gives the pull requests changed most recently,
  newest first, each with its number, title, state (`open`, `closed`,
  `merged`), date and address. `dashboard.py` reads them through it, and
  still falls back to the git history when the service does not answer.
- AC-4. `forge.py approvals PR` prints the people whose latest review
  of the pull request approves it, one per line. A later request for
  changes, or a dismissal, takes the approval away. A plain comment does
  not.
- AC-5. `review.py record --ci PR` reads the comments of the continuous
  integration through `forge.py`, and still counts only the comment of
  the CI's own account.
- AC-6. `forge.py secret NAME` says whether the secret exists (exit 0
  or 1). `forge.py secret NAME --set` saves the value read from standard
  input, which never reaches a command line, a file or the output.
- AC-7. `forge.py protect NAME --check C ... [--approvals N]` writes the
  protection of the default branch, under that name, and updates it in
  place when it exists: changes only by pull request, the checks named,
  N approvals (0 by default), a change to the files of `CODEOWNERS`
  waiting for a code owner, the admins allowed to bypass only through a
  pull request, and no deletion or force push. It prints `created` or
  `updated`. When the service refuses (GitHub Free on a private
  repository), it exits 1 with the service's message.
- AC-8. `setup-github.sh` keeps its behaviour, its options and its
  messages, now through `forge.py`.

## Out of this item

- Posting a comment on a pull request: its first user is the notice to
  the affected pull requests in S2 (B-010). The automatic review posts
  its own comment from its GitHub workflow, which the GitLab backend
  rewrites anyway (S-054).
- The address of the dashboard's page and of a pull request for the
  dashboard's buttons: S4 (B-011).
- The GitLab and Gitea backends: S-054 and S-055 in S6.
- Approvals by the size of the team: `--approvals` exists here, and
  S-003 decides the number.

## How it is checked

`tools/test-kit.sh`: the steps of the installer and of `setup-github.sh`
on the fake GitHub CLI cover AC-6, AC-7 and AC-8 (same ruleset, secret
through a pipe, `created` then `updated`, the refusal of GitHub Free).
A new step runs `forge.py approvals` and `forge.py prs` on canned
answers of the fake CLI for AC-3 and AC-4, and a grep of the template
for `gh` calls outside `forge.py` for AC-1.

## Assumptions

None that the owner needs to confirm. The choice of the backend is left
out until a second one exists: `forge.py` speaks GitHub, with a
comment naming the backends to come (S-054, S-055). A `shortcut:` marker would put the limit in the ledger of every project made from the template, so the comment is plain.

## Questions for the owner

None.
