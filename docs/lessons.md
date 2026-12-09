# Lessons

What went wrong in Project Kit Co-op, and the guard that now prevents it.
The rules of [AGENTS.md](../AGENTS.md) were born this way: a complication
or a failure that the owner caught became a rule. This page keeps that
going without the owner having to write the rule.

A row is added when the owner corrects an agent or has to repeat an
instruction, when a check or a review catches what a rule should have
prevented, when the same mistake happens twice, or when work is redone
because something was not specified.

## The register

| Id | Date | What went wrong | Cause | Guard | Status |
| --- | --- | --- | --- | --- | --- |
| L-001 | 2026-12-07 | Three choices about the goal (the same kit or a separate one, who pays the automatic review, the language of the repository) were recorded as assumed on 2026-12-02 and waited five days while the plan was built on them; the owner replaced the three, and the plan, the inventory and the language of every record were redone | Rule 3 gives the goal and the scope to the owner, and it was not applied: a choice the owner had not mentioned was read as left unspecified, although it shaped the target. The reports listed the assumed decisions and did not ask | A paragraph in the skill `record-decision`, in "When you settle what the owner left open": a choice that shapes the target is asked at once with a recommendation, and only what can be replaced without redoing the plan is assumed. It was applied on the same day to the licence of the kit | proposed |
| L-002 | 2026-12-08 | The CI of pull request #29 failed because one commit subject had 73 characters; the branch was squashed again into #30 | The subject was checked only by the CI (`check-pr.py`), after the push, and a force push to fix it was refused | Step 11 of `close-task-set` runs `scripts/check-pr.py` with the branch, the commits and the description before the pull request is opened | guarded |
| L-003 | 2026-12-08 | The Agreement check failed on its own pull requests twice: #34 because the base had no `agreement.py`, #35 because the base's `agreement.py` did not know the new flag `--comment` | A workflow runs from the pull request while the check runs the script of the base, by design, and nothing said that the two must work across one version of difference | The run step of `agreement.yml` says it, passes a new flag only when the base's script lists it in `--help`, and passes when the base has no script | guarded |
| L-004 | 2026-12-08 | The `Agreement` check of S2 was meant to stop a pull request from changing its own ruler, and the security audit found that a pull request could rewrite its workflow and pass it | GitHub runs `pull_request` workflows from the pull request, the required check is bound only to its name and app, and code owner review was turned off in a team | Code owner review stays on in every ruleset, with a second owner for each line (D-049), and `tools/test-kit.sh` fails if a team ruleset turns it off | proposed |
| L-005 | 2026-12-08 | In the S3 rehearsal the owner was told to press GitHub buttons by names that the current screens no longer have | The steps were written from memory of GitHub's interface; the rule of `write-setup-wizard` against guessing a screen did not reach steps written in a report | `report-to-owner` says that a step in a service gives the page's address or a command, never a button not seen there | proposed |
| L-006 | 2026-12-08 | The review workflow of #52 did not start: a one-line `run:` held `: ` and was not valid YAML, so the required check never reported and the pull request stayed blocked | The kit's test reads the workflows as text with patterns, which an invalid file passes | `tools/test-kit.sh` parses every workflow as YAML (Ruby, else PyYAML) and fails on one that does not load | guarded |
| L-007 | 2026-12-08 | The S6 security audit found that the review of GitLab and Gitea, built to run only the base branch's scripts, still ran the hooks of the merge request's own Claude settings and wrote through links the request committed in `.review`, beside every token | The guard of S2 named the scripts, the prompt and the schema, and nothing named the other files a tool reads from its working folder: its settings, its hooks and the folders it writes | `review-ci.sh` starts Claude with `--setting-sources user` from an empty home and makes `.review` fresh; `tools/test-services.py` commits `.review` as links and fails if one is followed, and `tools/test-kit.sh` fails if either guard leaves the script | guarded |

| Column | Meaning |
| --- | --- |
| `Id` | `L-` and a number of at least three digits, never reused |
| `What went wrong` | The event, in one sentence, without blame |
| `Cause` | Why it could happen: no rule, an unclear rule, a rule nobody applied, something not specified |
| `Guard` | What now prevents it, and where: the check, the skill, the rule or the page |
| `Status` | `open` (no guard yet), `guarded` (the guard is in this project), `proposed` (worth taking to the template), or `in template` with the pull request that took it there |

## Choosing the guard

Take the first of these that would have caught the problem:

1. **A check** in `scripts/` that `scripts/check-all.sh` and the CI run.
   It costs nothing when it passes, and it cannot be forgotten.
2. **A line in the skill** that runs at that moment.
3. **A sharper wording** of a rule that already exists in AGENTS.md.
4. **A new rule** in AGENTS.md, only when none of the others can do it.

A default of design or of code goes in [engineering.md](engineering.md).
AGENTS.md is read at the start of every session, so it stays short: when
a rule needs detail, the detail goes to a page of `docs` or to a skill.

## Taking a lesson to the template

A lesson that would help any project, not only this one, gets the status
`proposed`, and the owner is told. The `update-from-template` skill says
how it travels to the template this project was made from
([kit.md](kit.md)).
