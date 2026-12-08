# S-008: the conventions of branch, commit and pull request

## Goal

Every pull request says who asked for it and which agent wrote it, and
its branch and commits follow one convention, so that in a team the
history can be read by person and by agent. The CI checks it, since
the guarantee is there (D-012).

## Acceptance criteria

- AC-1. The template's pull request form starts with two lines,
  `Requested-by: LOGIN` and `Agent: NAME`, where the agent is the
  agent and model that wrote the change, or `none` when a person did.
- AC-2. `scripts/check-pr.py` fails, naming the problem, when:
  - the description has no `Requested-by:` line, or its login is not a
    member of `docs/team.toml`;
  - the description has no `Agent:` line, or it is empty;
  - the branch is `main`, or its name is not lower case letters,
    digits, `.`, `_`, `-` and `/`;
  - a commit of the pull request, other than a merge, has a subject
    longer than 72 characters, or none.
- AC-3. `checks.yml` runs it on every pull request not opened by a bot,
  with the description, the branch and the commits of the pull request.
  The description reaches the script through the environment, never
  through the text of a command.
- AC-4. `CONTRIBUTING.md` states the conventions in a few lines.

## Out of this item

- Trailers in each commit: the pull request carries them once, and a
  squash merge keeps its description.
- Who may be named in `Requested-by` beyond the members, such as a
  client: a project adds its own rule.

## How it is checked

`tools/test-kit.sh` runs `check-pr.py` on a good description and on one
broken way per line of AC-2, and checks that the workflow passes the
description through the environment.

## Assumptions

- The branch name is free inside those characters; a prefix per person
  or per item is a choice of the team, not a check (D-045, assumed).

## Questions for the owner

None.
