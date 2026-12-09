# Parity of the services

What a team gets on each repository service (D-016, D-020, S-056). The
kit's test checks every operation on fakes of GitLab and Gitea
(`tools/test-services.py`); this page is the check on real repositories.
Each cell says whether the guarantee holds, by which means, and the day
it was last checked; `tools/parity.py PROJECT --write`, run by the owner
in a clone of a project of that service, writes its column. Until then a
cell says how the kit means it to hold. The columns of GitLab and Gitea are left to the
community after 1.0.0 (D-057): a report in the [issues](https://github.com/brahm/project-kit-co-op/issues), with the
output of `tools/parity.py`, fills them.

| Guarantee | GitHub | GitLab | Gitea |
| --- | --- | --- | --- |
| `no-push`: nobody pushes to `main`; changes arrive by pull request | ruleset `coop-kit: main` (not checked yet) | `main` protected, no push (not checked yet) | branch protection, no push (not checked yet) |
| `checks`: the checks hold the merge | required checks of the ruleset (not checked yet) | pipelines must succeed (not checked yet) | required status checks (not checked yet) |
| `agreement`: the agreement of `docs/team.toml` holds the merge | `Agreement` required (not checked yet) | the `Agreement` job of the pipeline; approval rules only on a paid plan (not checked yet) | `Agreement` required (not checked yet) |
| `own-checks`: a pull request cannot change its own checks | code owners on `.github/` (not checked yet) | the CI file in another project (`--ci-project`) (not checked yet) | `Agreement` and `Review` on `pull_request_target` (not checked yet) |
| `review`: the automatic review comments on each pull request | `claude-code-action` (not checked yet) | `scripts/review-ci.sh` (not checked yet) | `scripts/review-ci.sh` (not checked yet) |
| `record`: the dashboard is recorded on `kit-data` after a merge | the `record` job (not checked yet) | the `record` job (not checked yet) | the `record` job (not checked yet) |
| `dashboard`: the dashboard is published | GitHub Pages (not checked yet) | GitLab Pages (not checked yet) | an artifact of each run, by hand (not checked yet) |

## What it decides

D-020: Gitea stays if `review` holds there. A cell that says NO is a
backlog row of the phase in progress, or a line of `docs/kit.md` that
tells the team what the service does not give.

## How to check a service

1. Make a project with the kit on the service (`coop-kit new`, then push
   it there), and run its setup script (`coop-kit github`, `gitlab` or
   `gitea`).
2. Open one pull request and merge it, so that the review comments and
   the record runs.
3. In the kit's clone: `tools/parity.py ~/path/to/that/project --write`,
   then commit `docs/parity.md` in a pull request.
