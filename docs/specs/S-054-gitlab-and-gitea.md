# S-054 to S-056: the GitLab and Gitea backends, and their parity

## Goal

A team on GitLab or Gitea gets what a team on GitHub gets, as far as
the service allows (D-020): the same scripts, through `forge.py`; the
same checks, the automatic review, the agreement and the dashboard, in
the service's own CI; and the protection of `main`, set by one command.
The parity test checks one list of guarantees on the three services and
says, for Gitea, whether the automatic review runs in its CI, which
decides whether Gitea stays (D-020).

## Acceptance criteria

### The service of a project

- AC-1. `forge.py` picks its backend by `service` in `docs/team.toml`
  (`github`, `gitlab` or `gitea`); without it, by the remote `origin`:
  a host `github.com` is GitHub, a host `gitlab.com` or one that starts
  with `gitlab.` is GitLab, and anything else is GitHub until `service`
  says otherwise. `forge.py service` prints the one in use.
- AC-2. Every operation the scripts import from `forge.py` (`repo_here`,
  `login`, `prs`, `ci_comments`, `comment`, `draft`, `approve`,
  `review`, `opened`, `agent`, `merged`, `open_prs`, `files`, `label`,
  `approvals`, `failures`, `has_secret`, `set_secret`) has a GitLab and a
  Gitea version with the same arguments and the same answer, and no
  other script learns which service it is. A merge request and a Gitea
  pull request are "pull requests" to the scripts.
- AC-3. GitLab goes through its CLI, `glab api` (pinned in `mise.toml`);
  Gitea through its REST API with the token of `GITEA_TOKEN`, from the
  standard library, with no new dependency. A secret still passes only
  through standard input or memory, never a command line.

### GitLab (S-054)

- AC-4. The template has a `.gitlab-ci.yml` with the jobs of the GitHub
  workflows: the rules checks and the contracts, the code review check,
  the Agreement, the automatic review on each merge request, the record
  on `kit-data` after each merge, and the dashboard on GitLab Pages.
- AC-5. `setup-gitlab.sh` (and `coop-kit gitlab`) makes a project
  access token for the CI, or on a plan without them takes the token of
  an account the leader names in `ci_account` of `docs/team.toml`
  (D-055), and saves it and the review's token as masked
  CI variables of the environment `coop-kit`, which only the jobs that
  run the base branch's scripts declare: a job that runs a merge
  request's code never sees them. It protects `main` (no push, merged by
  developers) and turns on "pipelines must succeed" and "all threads
  resolved", which hold on the Free plan. With two members or more, an
  approval rule asks for one approval where the plan has approval rules,
  and says plainly when it does not (Free). GitLab starts no pipeline
  when someone approves: the Agreement job is run again from the merge
  request's page.
- AC-6. On the Free plan, where a merge request runs its own copy of the
  CI file, `setup-gitlab.sh --ci-project GROUP/NAME` points the
  project's CI configuration at a copy in another project that only the
  leader can change, so a merge request cannot rewrite its own checks.

### Gitea (S-055)

- AC-7. The template's workflows run on Gitea Actions (`.gitea/workflows`
  with the same jobs; the agreement and the review on
  `pull_request_target`, from the base branch, D-056), the automatic
  review runs the agent's CLI there instead of the GitHub action, and the dashboard is kept as an artifact
  of the run (or published on a host of the team, named in
  `docs/dashboard/README.md`).
- AC-8. `setup-gitea.sh` (and `coop-kit gitea`) saves the review's
  token as an Actions secret and protects `main` through the API: no
  push, the required checks, and with two members or more one approval.

### Parity (S-056)

- AC-9. `docs/parity.md` lists the guarantees (the checks hold the
  merge, the agreement holds the merge, a pull request cannot change its
  own checks, the automatic review comments, the record after a merge,
  the dashboard published, the protection of `main`) and, for each
  service, whether it holds, by which means, and the date it was last
  checked on a real repository.
- AC-10. `tools/parity.py PROJECT` checks the list on a clone of a real
  project of the service, with the leader's sign-in, and writes the
  column of that service. Run by the owner (`write-setup-wizard`).

## Out of this item

- Cloud sessions on GitLab or Gitea (D-020: only with GitHub).
- Self-hosted GitLab behind a name that does not start with `gitlab.`:
  it works with `service = "gitlab"` in `docs/team.toml`.

## How it is checked

`tools/test-kit.sh` runs every operation of AC-2 on a fake `glab` and a
fake Gitea server (a local `http.server` with canned answers), parses
`.gitlab-ci.yml` and the Gitea workflows as YAML, and runs the setup
scripts on the fakes. AC-9 and AC-10 are checked on real repositories
by the owner.

## Assumptions

- D-054 (assumed): the service comes from `docs/team.toml` and then the
  remote; Gitea through its REST API and a token in the environment,
  because its CLI `tea` has no generic API command in every version.

## Questions for the owner

A GitLab project and a Gitea instance for AC-10, asked when it comes.
