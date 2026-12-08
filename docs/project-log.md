# Project log

The history of Project Kit Co-op from its first day, written to be read on
its own: what was done, each decision with its reason, and what each
decision led to. It is the source for posts about the project and for the
project page, and the long form of [decisions.md](decisions.md), which
keeps one row per decision.

**This is a living document.** Whoever closes a set of tasks adds an entry
to [the timeline](#timeline) and, when a decision was taken or replaced, to
[the decisions](#decisions-with-their-reasons-and-consequences). See
[Keeping this log](#keeping-this-log).

Dates are the owner's local dates (America/Sao_Paulo). The owner writes
in Portuguese; their words are quoted here in translation. Until
2026-12-07 this log was written in Portuguese, and it was translated
when the repository became English (D-032).

## Project Kit Co-op in one paragraph

A kit made from Project Kit for teams that work on the same repository
with different people, machines and coding agents. Made by Brahm, who
decides and approves, with coding agents that write the code, the tests
and the documentation. On 2026-12-07 it is a plan waiting for approval.

## Why the project exists

In Brahm's words: to evolve the project kit, which today was made to be
used by a single person, on a single coding agent, in a single
repository, so that it comes to be used by several different people, on
different machines, with different coding agents, all using the same
project kit on the same repository.

## Timeline

### 2026-12-08: converting the records of an older kit (S-050, #29)

- `records.py migrate` takes a project's records to the formats of S1:
  the new columns filled with `-`, a page per decision built from the
  table and the log's section of reasons (which it removes), the
  sessions moved to the leader's file, and the dashboard's history
  committed to a local `kit-data` branch to push.
- The dashboard reads the local `kit-data` branch when `origin` has none
  yet, so a converted project shows its history before the push.
- `update-from-template` runs it after taking the scripts.
- A dry run on this repository's own records found two gaps before the
  merge: a heading that names a range ("D-004 to D-012") gave pages to
  its two ends only, and a subsection naming no decision was dropped
  with the section. Ranges are expanded, a shared section follows the
  row's own sentence on each page, and a subsection with no id stays in
  the log. The test covers both.
- Nothing left undone. This repository is its first real user, at the
  close of S1.

### 2026-12-08: owners for the notes of the brain (S-015, #28)

- A note can have an `Owner: HANDLE` line. `team.py codeowners` writes a
  CODEOWNERS line for each owned note, so the service asks the owner to
  review any change made by someone else. `brain.py check` refuses an
  owner outside the team, and an owned note CODEOWNERS does not name.
- The owner is per note: the notes sit in one folder, so an owner per
  folder had nothing to apply to.
- Using CODEOWNERS means giving a note an owner changes `.github/`,
  which the leader reviews. Recorded in the spec's assumptions.
- Nothing left undone.

### 2026-12-08: sessions per person (S-014, #27)

- `sessions.py` writes each session to the file of its member,
  `docs/dashboard/sessions/HANDLE.tsv`, as D-021 asked. A team of one
  writes to the leader's file without asking the service; a larger team
  asks `team.py who`, and a session nobody can be named for goes to
  `unknown.tsv`.
- `record_sessions = false` in `docs/team.toml` turns the record off,
  and `team.py check` refuses another value.
- The dashboard reads the folder and the older single file, so projects
  made before this version keep their history.
- A first version marked the call to the service with a `shortcut:`
  comment in the template, which put a shortcut in the ledger of every
  new project; the test of the ledger caught it and the comment became a
  plain one.
- Nothing left undone. A view per person on the dashboard is not part of
  the item.

### 2026-12-08: the scope ledger by change (S-043, #26)

- The ledger already stored each change as a count, not a total, so
  parallel pull requests add up; what was missing was which items. Rows
  now have `change` (`+ID`/`-ID`) and `branch`. `--scope` fills them by
  comparing the inventory with the merge base.
- `check-records.py` compares the items that entered or left the scope
  in the change with those its new ledger rows name. A swap of one item
  for another, which kept the count and passed every check, now fails.
- The row keeps the branch rather than the pull request, whose number
  does not exist when the row is written (spec S-043).
- Nothing left undone.

### 2026-12-08: the owner and the dependencies of each item (S-062, #25)

- The inventory of the template gains `owner` and `depends`, after
  `phase`, as D-025 asked. `check-records.py` checks them on every run:
  the owner must be in `docs/team.toml` or `-`, each dependency must
  exist, and a circle is named with its items.
- `plan-task-set` reads the dependencies before the work and writes the
  owner; `defer-work` empties the owner of an item that moves whole.
- Nothing left undone. Claiming and suggesting items are S3 work, and
  existing inventories get the columns through S-050.

### 2026-12-08: the record TSVs joined by id (S-012, #24)

- New `scripts/records.py`, a merge driver for the record TSVs. A row
  is known by its first column, or by the whole line in a ledger led by
  a date. A change from one side is taken, the same change from both
  once, and two different changes of one row are a conflict. With
  `merge=union` the row came out twice and a deleted one came back.
- git keeps a driver in the clone's config, which a clone does not
  carry, so `status.py` runs `records.py install` at every session
  start. The driver that runs is a copy in the git directory, so a
  branch being merged cannot swap it for its own.
- The backlog has an `owner` column, checked against `docs/team.toml`.
- A test that relied on union, two branches taking the same inventory id,
  now expects a conflict at the merge; the check that names an id used
  twice is still tested on a file joined without the driver.
- Nothing left undone. Existing backlogs get the column through
  `records.py migrate` (S-050).

### 2026-12-08: the HISTORY and the log as fragments (S-011, #23)

- A set of tasks now writes its HISTORY lines in `changes/NAME.md` and
  its log entry in `docs/log/NAME.md`, named by the date and the branch.
  `.gitattributes` already joined the two files when git merges, but
  GitHub's merge button does not read it, and two pull requests that
  added at the same place showed a conflict. Separate files have none.
- New `scripts/fragments.py`: `check` refuses a malformed fragment (in
  `check-all.sh` and the CI), `log` folds the entries into the timeline
  at the close of a phase, and `history VERSION` writes a release from
  them, taking in the lines of a section still headed "(unreleased)" so
  that a project's existing history is kept.
- `check-records.py` takes a fragment for its record. `brain.py`,
  `check-docs.py`, `ids.py` and the review fingerprint treat the
  fragments as they treat the records. Rules 21 and 22, `close-task-set`,
  `close-phase`, the pull request form and the READMEs say where to write.
- Nothing left undone. This repository moves to fragments with its other
  records when S1 closes (S-050).

### 2026-12-08: the dashboard recorded by the CI (S-013, #22)

- A pull request no longer runs `dashboard.py --record`. After each
  merge into `main`, a job of `checks.yml` runs it and commits
  `history.tsv`, `snapshot.tsv` and `changes.tsv` to the branch
  `kit-data` with git's plumbing, so the working tree of the CI is never
  committed. `dashboard.py` reads the three from `docs/dashboard/` when
  they are there (a project without the CI) and from `origin/kit-data`
  otherwise; the Pages workflow fetches that branch before building.
- `check-records.py` lost its first check, `status.py` its line on
  changes not recorded, and rule 20 of the template's `AGENTS.md` now
  says that the CI records the dashboard.
- The start of the scope ledger was written by the first `--record` of
  `start-project`; it is now written by the first `--scope` of a project
  whose ledger is empty.
- Assumed: the branch is `kit-data`, written only by the CI with the
  workflow's token and not under a ruleset (D-047). Brahm confirms or
  replaces it.

### 2026-12-08: one page per decision (S-009, #21)

- A decision of the template is a page, `docs/decisions/D-nnn.md`, with
  its date, status, who proposed it and its pull request, and the
  paragraphs Decision, Why, What followed and Consequences.
  `scripts/decisions.py index` writes the tables of `docs/decisions.md`
  from the pages, so the dashboard, `status.py`, `check-docs.py` and the
  automatic review read the index as before.
- The reasons of a decision move from the project log to its page; the
  template's log keeps "What changed direction". `record-decision` and
  `start-project` write pages, and `ids.py renumber` renames one.
- Without `docs/decisions/` the index is left alone, so a project made
  before this change keeps its table until S-050 converts it. This
  repository is converted when S1 closes.

### 2026-12-08: the ids of the records across branches (S-010, #20)

- Phase S1 started. `scripts/ids.py` reads the registers of `D-`, `B-`,
  `L-` and the inventory's prefixes in the working tree and in every
  branch pushed to `origin`: `next` gives the number above all of them,
  `check` names an id this branch added that `main` or another branch
  added too since they parted, and `renumber` moves a row and its
  citations, refusing once `main` is in (the two rows could no longer be
  told apart).
- The skills that add a row take the id from `next`, and
  `close-task-set` runs `check` before taking `main`. No check in the
  CI: `check-docs.py` already refuses a repeated id on the merge result.
- The template's version moves to 0.3.0, unreleased, for S1 (D-041).

### 2026-12-08: the close of phase S0 (#19)

- Pull requests #9 to #18 were merged into `main` in order, with
  Brahm's approval. The ruleset of `main` (B-005) could not be written
  from the agent's environment, whose proxy refuses that call; Brahm ran
  `scripts/setup-github.sh` with the three required checks on his
  machine. The API shows "coop-kit: main" active on the default branch:
  changes by pull request only, the review, records and kit-test checks
  required, the code owner's review for the files that judge a change,
  and the admins' bypass through a pull request. B-005 is done and S0
  closes with its backlog at zero.
- The estimate: S0 took 2 days of its 7, because its items were scripts
  and checks the plan had already specified. The total goes from about
  70 days to about 65 (49 to 94), again without extrapolating the saving
  to the other phases.
- The two audits of the close ran: `ponytail-audit`
  ([audits/2026-12-08.md](audits/2026-12-08.md): one high, seven
  medium, four low) and `security-audit`, quick, on the changes since
  K0 (nothing confirmed, four leads needing validation, S-004 to S-007).
- Fixed in this phase: the review fingerprint now leaves out the
  context, the blob hashes and the line numbers, so taking `main` into a
  pull request keeps its review (B-014, with a step of the team
  scenario that failed before); the checks run again on an edited
  description (B-017); `close-task-set` names the `Requested-by` and
  `Agent` lines (B-018); `init-project.sh` guesses the leader from the
  login of `gh` first (B-019); a member given to a run again of
  `install.sh new` is added, and `team.py add` skips one already there
  (B-015); `install.sh detect` reads `team.toml` as data and
  `setup-github.sh` uses the kit's own `forge.py`, so neither runs a
  script of the folder it was pointed at (S-006, B-023).
- The kit that runs this repository is now the template of 0.2.0, with
  `docs/team.toml` (a team of one, Brahm the leader), `forge.py`,
  `team.py`, `check-pr.py` and the conventions check in the CI. The
  root `AGENTS.md` keeps its own introduction.
- 0.2.0 is dated in HISTORY.md: S0 is the phase of that minor step
  (D-041).
- Left for later phases: `--member` on `update` and `existing` (B-016,
  S3), the review that runs the model again on an unchanged change
  (B-021, S3), the security leads S-004 and S-007 (B-022, B-024, S2),
  `setup-github.sh` on a project made before 0.2.0 (B-020, S6).

### 2026-12-08: a clone made on Windows (S-006, S-007)

- The template's `.gitattributes` starts with `* text=auto eol=lf`, so
  the scripts keep LF line ends even in a clone made on Windows.
- `check-docs.py`, run by `check-all.sh` and the CI, fails when
  `.agents/skills` or `.pi/skills` is neither a link to `.claude/skills`
  nor an equal copy: a copy (`init-project.sh --copy`) that lags, or a
  link that a clone without links turned into a file. The message gives
  the command that fixes it. The plan's other way, a fix at `join` (S3),
  is not needed with this check.

### 2026-12-08: the three security leads of K0 (B-007 to B-009)

- S-001 is confirmed, medium, and fixed. Run locally with a scratch
  home, `install.sh existing` on a repository whose `.claude` linked to
  that home's `.claude` wrote the kit's allow list and hooks into the
  user's own `settings.json`. Those hooks then run in every project the
  user opens. The merge of the installer now writes nothing whose real
  path leaves the project and lists it as left alone, and the choice of
  the cross review checks the same before it writes. The kit test tries
  both with links to outside files.
- S-002 and S-003 are rejected. Both need a pull request from a branch
  of the repository itself, since GitHub gives no secrets to a fork and
  the review skips one. Its author therefore has write access, and the
  `pull_request` event runs the workflow of the pull request itself, so
  they could change `review.yml` directly to the same end. Neither
  crosses a boundary that write access has not already crossed; under
  D-014 every collaborator has it. What is left: an automation token
  with write access but without the `workflow` scope could reach the
  token of the review through the fallback or through the checkout's
  settings. The kit gives such a token to nobody, so this is noted here
  and not built against.

### 2026-12-08: the team scenario of the test suite (S-080)

- `tools/test-kit.sh` makes a project of two members, ana (the leader)
  and bia, on a local bare remote with a clone for each. Both branches
  add a HISTORY line and a project log entry at the same place. Ana's is
  merged first, and Bia's takes `main` in without a conflict, keeping
  both, so the `merge=union` of the records is tested across clones.
- A fake GitHub CLI answers the reviews of each pull request from a file.
  `team.py agreement` refuses Bia's change of scope with no approval and
  accepts it with Ana's, read through `forge.py approvals`. `check-pr.py`
  passes on Bia's branch.
- The claim of an item (S-016) and the sync with `main` (S-017) add
  their tests to this scenario in S3.

### 2026-12-08: the conventions of a pull request (S-008)

- The template's pull request form starts with `Requested-by: LOGIN`
  and `Agent: NAME`. `scripts/check-pr.py` fails a pull request whose
  `Requested-by` is missing or not a member of `docs/team.toml`, whose
  `Agent` is missing, whose branch is `main` or not in lower case
  letters, digits, `.`, `_`, `-` and `/` (D-045), or whose commits have
  a subject that is empty or longer than 72 characters.
- `checks.yml` runs it on every pull request not opened by a bot. The
  description reaches it only through the environment, and the kit test
  fails if a `run` line of the workflow expands text of the pull
  request.
- `CONTRIBUTING.md` of the template states the four conventions.
- This repository's own pull requests do not carry the two lines yet:
  its kit takes them with the template of 0.2.0, at the close of S0.

### 2026-12-08: the installer knows the team (S-004)

- `install.sh` takes `--leader` (passed to `init-project.sh`) and
  `--member`, once per person, which `team.py add` writes into
  `docs/team.toml` with the leader's language and time zone. A member
  that is not a login stops the installer.
- With GitHub, the leader is the login `gh` is signed in as, which
  closes the low point of the review of S-001: the owner of `--repo`
  may be an organisation.
- `detect` and `auto` show a line `Team:`: the team of a project that
  has one, the one the plan will write, or that a project of an older
  kit has none yet.
- A team of two or more gets a warning in capitals where nothing stops
  a merge without another person's approval: from the installer without
  GitHub, and from `setup-github.sh` when the ruleset is not saved.
- The three manuals name the options, and `INSTALL.md` and
  `INSTALACAO.md` show the line `Team:`.

### 2026-12-08: the protection of main by the size of the team (S-003)

- `setup-github.sh` reads the size of the team (`team.py size`) and
  writes the ruleset through `forge.py protect`. With one member the
  ruleset is the one of 0.1.0. From two on: one approval, required checks
  on a branch up to date with `main`, and no bypass.
- In a team the code owner's review is not required: the leader is the
  one code owner and could never approve their own change, so the
  approval of another person guards those files instead.
- A team that cannot be read writes no ruleset, and the script says
  why; it never falls back to the weaker protection.
- Moved to S2: in a team, the files that judge a change need another
  person's approval but not the leader's until S-041 (B-013, a medium
  point of the review), and whether a push after the approval dismisses
  it (B-012),
  which the `Agreement` check decides. Running the script again when
  someone joins is S-029 (S3); until then the leader runs it.

### 2026-12-07: the review gate in the CI (S-005, B-006)

- `checks.yml` of the template and of this repository gains a step that
  fails a pull request whose code has no review recorded, or whose last
  review left a critical or high finding open. It runs `review.py check
  --strict` on the pull request's own commit (`--head`), since the CI
  checks out a merge commit, and a mistake of the check fails it instead
  of letting it pass. It is a step of the job that `setup-github.sh`
  already requires, so no ruleset changes its list.
- The same job now runs `team.py check`, `security.py check` and
  `brain.py check`, as `check-all.sh` does (B-006). This repository's
  copy leaves `team.py` out until its kit takes the template of 0.2.0.
- The local hooks keep refusing `gh pr create` without a review: in
  Claude Code a hook that lets the command through shows nothing to the
  agent. Brahm chose to keep the refusal (D-044), so S-005 is done.
- B-005 (the kit test as a required check here) waits for S-003, the
  protection of `main`, which writes the ruleset.

### 2026-12-07: the team, team.toml and team.py (S-001, S-002)

- The template has `docs/team.toml`, as the plan drew it, plus an
  optional `email` per member (D-042). `init-project.sh` fills it with
  one member, the leader, whose login comes from `--leader`, otherwise
  from the owner of `--repo`, otherwise from the git user, and refuses
  one that is not a login.
- `scripts/team.py` checks the file in `check-all.sh`, says who the
  collaborator of a session is (`who`), who must agree to a change of a
  class and whether the approvals given hold (`agreement`), and writes
  `.github/CODEOWNERS`, now with `docs/team.toml` among the files that
  wait for the leader. A team of one agrees to everything by itself.
- `forge.py` gained `login`, for `who`.
- "The owner" of the rules is the leader, said once at the top of the
  template's `AGENTS.md` and of the user-level rules (D-043). The
  desktop instructions keep "the owner": a Claude Project without a
  repository has one collaborator (D-022).
- Read in the plan: `all` is all the other collaborators, the leader
  among them, so `leader or all` asks the leader of anyone else until
  S-059 (S2) lets the others suffice after `response_days`. The spec
  says so.
- Left undone: nothing of S-001 and S-002. The team section of the rules
  is S-022, and `install.sh --leader --member` is S-004.

### 2026-12-07: the service layer, forge.py (S-048)

- `project-template/scripts/forge.py` is the one place where the
  template's scripts talk to the repository service, with the GitHub
  backend through `gh`. It gives the repository of the folder, the
  recent pull requests, who approves a pull request now, the comments of
  the CI's own account, a secret (read through a pipe) and the ruleset
  of `main`, which takes a number of approvals for S-003.
- `dashboard.py`, `review.py record --ci` and `setup-github.sh` go
  through it. `setup-github.sh` keeps only the sign-in of the GitHub CLI.
  The GitHub workflows keep their own `gh` calls, because the GitLab
  backend rewrites the CI anyway (S-054).
- The criteria are in `docs/specs/S-048-forge.md`. The kit test gains a
  step that fails when a script calls the service's CLI itself, and
  checks the approvals (a comment keeps one, a request for changes or a
  dismissal ends it) and the pull requests on canned answers.
- Left undone: posting a comment (B-010, S2, for the notice of S-045)
  and the addresses for the dashboard's buttons (B-011, S4). Neither has
  a user yet.
- The limit "GitHub only" is a plain comment, not a `shortcut:` marker:
  a marker in the template would put it in the ledger of every project
  made from it.

### 2026-12-07: phase S0 started, the installed kit updated (B-003)

- Phase S0 started after pull request 8 closed K0. HISTORY.md opens
  0.2.0 (unreleased) and the template's `docs/kit.md` takes it (D-041).
- The kit that runs this repository went from the template of 1.22.0
  to the template of 0.1.0: the changes the template had since 1.22.0
  were applied to the root files with a three-way merge, keeping what
  was fitted here. In: `.gitattributes` with the records joined by
  `merge=union`, `scripts/dashboard.py` and `scripts/check-docs.py`,
  the skill `close-task-set`, the ruleset name `coop-kit: main` of
  `scripts/setup-github.sh`, and the dashboard README. `docs/kit.md`
  now names this repository as its template, version 0.1.0.
- `scope.tsv` was rewritten by the next `--record` to the format of
  1.23.0, which stores the items each change adds or cuts instead of
  the total; the totals stayed the same (76 items).
- Left out: nothing of the template's changes. The template's own
  `scope.tsv` header is not taken, since that file is the project's.

### 2026-12-07: phase K0 closed

- Pull requests 3 to 7 entered `main` at Brahm's request, in order, as
  merge commits. K0 had its 7 items done and its backlog at zero.
- The audit of the repository (`docs/audits/2026-12-07.md`) found
  nothing critical or high, 8 medium and 5 low. Six were fixed in the
  pull request of the close: `coop-kit github` now refuses a project of
  the original, the refusal is tested on every command, a check refuses
  a line of the product that keeps the original's names, the section
  "Two kits" of `AGENTS.md` points to the original's rules for changing
  the product, and two lines of `docs/upstream.md` were corrected. Four
  moved to S0 (B-003 to B-006).
- The security audit (`quick`, the whole repository, the first one)
  confirmed nothing and left three leads that need a fact from outside
  the source, registered as S-001 to S-003 in `docs/security` and moved
  to S0 as B-007 to B-009. It ended `incomplete`: one candidate was not
  validated within its budget of 14 agents, and its roles ran one after
  the other in one context, not isolated. The next audit takes both.
- The estimate: K0 took 1 day of its 7, because the import and the
  renames were mechanical. The total went from about 76 days to about 70
  (54 to 99), without extrapolating the saving to the other phases.
- Brahm answered the questions of the close: D-035 and D-039 confirmed,
  D-034 replaced by D-040 (a fork of the original), and the version
  moves one minor step per phase (D-041), so K0 closes as 0.1.0. The
  installed kit stays at 1.22.0 until B-003.

### 2026-12-08: B-002 done in the original, and 1.23.1 taken

- Brahm chose to fix B-002 in the original. Pull request 44 of
  brahm/project-kit has its installer refuse a project of the Co-op kit,
  as version 1.23.1; Brahm approved it and asked for the merge.
- 1.23.1 came in by the routine. Its only change is that refusal, which
  has no place in the Co-op installer, so every file it touched kept the
  Co-op side; `docs/kit.md` now names 1.23.1 as the original.
- Neither kit goes over the other's projects now (S-073). The backlog of
  K0 is at zero.

### 2026-12-08: version 1.23.0 of the original taken

- The original released 1.23.0 the same day, which keeps the records
  right when pull requests run in parallel. It came in by the routine of
  `docs/upstream.md`, the first time it ran (S-077): one commit on
  `upstream/project-kit`, then a merge into a work branch.
- Five files conflicted, each solved by the table of `docs/upstream.md`.
  The original's new rule for a pull request that another overtook
  became a line of "Two kits in one repository" in `AGENTS.md`.
- The original's test of the order of the versions in `HISTORY.md`
  failed on 0.1.0 above 1.23.0. It now checks the two runs apart, cut at
  the version of the original that `docs/kit.md` names, which also
  catches that row going stale.
- Not done here: the kit installed at the root, which runs this project,
  stays at 1.22.0. Taking 1.23.0 there is the `update-from-template`
  skill, in a pull request of its own.

### 2026-12-08: the README and the manuals of the Co-op kit

- README.md and LEIA-ME.md open with what the Co-op kit is and what
  version 0.1.0 holds, add teams to "Who it is for", and gain a section
  on when the original is the better choice. The rest stays the
  original's text, which describes what both kits share, so that each
  new version of the original still merges (S-076).
- The manuals and the agent's procedure use the Co-op name, and say
  that a project of the original is left as it is.
- The landing page is not published until phase S7. The links to the
  guides go to the original's site, with a note to type `coop-kit`
  where they say `agent-kit`, and the Website link was taken out
  (assumed: the address of the Co-op site would show nothing).

### 2026-12-08: the checks of the kit under the new name

- The automatic review of the CI read the template's decision log, which
  is empty, and its review page and scripts. `tools/build-kit.py` now
  keeps the template's paths, so the review of this repository reads the
  pages and scripts of the kit installed at its root, as in any project
  (B-001). It already wrote in Brazilian Portuguese; the backlog row was
  wrong on that point.
- With the suite passing under the new name, S-074 is done.

### 2026-12-08: the name, the version and both kits on one machine

- Brahm approved pull requests 1 and 2 and asked for the merge. Both
  entered `main` as merge commits, so that the branch
  `upstream/project-kit` stays in the history of `main` and the next
  version of the original merges against it.
- The kit is named Project Kit Co-op in the template, the installer,
  the manuals and the tools, and starts at 0.1.0 (S-072). `docs/kit.md`
  of a project names the version of the original the kit stands on.
- Both kits install on one machine (S-073): the command, the folder,
  the variables, the markers, the adoption branch and the ruleset of
  the Co-op kit have names of their own. Next to the original's, the
  rules for the user are written once (D-039, assumed), and the
  installer leaves a project of the original as it is and says so.
- The test suite gained a test of each, and checks the landing page
  against the last version released, since `HISTORY.md` now starts
  with the unreleased 0.1.0.
- Left undone: the original's installer still goes over a project of
  the Co-op kit. That needs a pull request to brahm/project-kit, and
  moved to the end of K0 (B-002).

### 2026-12-07: the licence of the kit

- The project's own files went from Apache-2.0 to MIT, the licence
  Brahm chose (D-037), in their headers and in the default of
  `REUSE.toml` (S-075). The imported tree was already credited to the
  original under MIT, and the adapted skills keep their licences.
- `reuse lint` passes on 302 files.

### 2026-12-07: the source of the original imported

- The files of Project Kit 1.22.0 came in as one commit on the branch
  `upstream/project-kit`, merged into `main` (S-038). Eight paths
  existed in both trees; each was settled by a rule written in
  [upstream.md](upstream.md).
- The original's test suite, `tools/test-kit.sh`, passes on the merged
  tree, and the CI runs it (`kit.yml`).
- The original's `site.yml` stayed out: it would publish the original's
  landing page here and share GitHub Pages with the dashboard. It comes
  back with S-079.
- The README and LEIA-ME are the original's with a note on top, because
  the test suite and the landing page read the skills from them. Their
  text for the Co-op kit is S-076, in this phase.
- The project's checks (`check-backlog.py`, `ponytail.py`,
  `check-docs.py`) now leave out the product's placeholders and the test
  suite's planted markers.
- Left for later in K0: the automatic review in the CI reads the
  template's decisions instead of this project's (B-001, with S-074).

### 2026-12-07: the plan approved, and phase K0 started

- Brahm approved the plan for development (D-038): "plan approved, you
  can start implementing".
- The approved state became the first commit of `main` in
  brahm/project-kit-co-op, with no earlier history. The first
  repository, brahm/project-kit-for-crews, keeps the history up to here.
- Phase K0, the base of the kit, started.

### 2026-12-07: a kit of its own, named Project Kit Co-op

- Brahm answered the list of decisions that waited for them. They
  replaced three: the version for teams is a separate kit (D-030), the
  team decides whose account pays the automatic review (D-031), and the
  repository is in English with a Portuguese version (D-032). They
  confirmed the others (D-011, D-012, D-017 to D-022, D-025 to D-028)
  and the order of the phases, with the agreement before the division
  of the work.
- The project was named Project Kit for Crews and, sixteen minutes
  later, Project Kit Co-op, in a new repository,
  brahm/project-kit-co-op, created to start with no history of versions
  or pull requests (D-033). No pull request and no version is opened
  before the plan is approved for development (D-036).
- The plan was redone for a separate kit, in [plan.md](plan.md): the
  repository in the mould of the original, the import of the source of
  1.22.0, both kits on one machine, the routine to follow the original
  and the migration of a project from the original. Assumed, waiting for
  confirmation, D-034 and D-035.
- The inventory went from 65 to 76 items in scope and from eight to
  nine phases: K0, the base of the kit, comes before S0. The estimate
  went from 62 to 76 working days.
- The records of the project were translated to English. The plan file
  became `docs/plan.md` and the inventory `docs/inventory/main.tsv`, so
  that a file name no longer carries the name of the project.
- A lesson was recorded (L-001): three choices about the goal had been
  filed as assumed and waited five days.
- Pull request 1 of the first repository, the update of the installed
  kit to 1.22.0, was closed without merge at Brahm's request. That
  update is part of the state the new repository starts from.
- Brahm chose the MIT licence for the kit, the same as the original
  (D-037).
- Nothing was left open but the approval of the plan. Nothing was
  pushed to the new repository.

### 2026-12-07: the plan read again by the purpose, and the prototype of the dashboard

- Brahm said what each version is for (D-024) and asked for the plan to
  be judged by that purpose, for a search of what already exists and
  for the dashboard taken to a project of several collaborators, with
  actions and mockups.
- The plan gained the division and the distribution of the work, the
  capacity of each collaborator, the team dashboard and the comparison
  with eight similar tools.
- The clickable prototype of the dashboard stayed in the branch
  `prototype/painel-do-time`: four views and three forms of distributing
  the work. Brahm chose to join two: the agent's suggestion on top and
  the board per person below (D-029).
- Assumed, waiting for confirmation, D-025 to D-028.
- The inventory went from 57 to 65 items in scope, and from seven to
  eight phases: S4 is the team dashboard, and the phases of contracts,
  of services and of the pilot became S5, S6 and S7. The estimate went
  from 51 to 62 working days.
- Nothing was left behind. The plan stayed on a branch stacked on the
  pull request of the update to 1.22.0, with no pull request of its
  own.

### 2026-12-07: plan for several collaborators

- The plan was redone on kit 1.22.0: the team that grows from one
  collaborator to several, the agreement and the propagation of a
  change of scope, the records without conflict, the three repository
  services and each scenario the kit supports today.
- Decided by Brahm: D-013, D-014, D-015 and D-016. Assumed, waiting for
  confirmation, D-017 to D-022. Replaced: D-005, D-006, D-007 and
  D-008.
- The inventory went from 37 to 54 items in scope and from six to seven
  phases; the estimate went from 32 to 49 working days.
- Later on the same day Brahm accepted three adjustments to the
  agreement (D-023), which took the inventory to 57 items and the
  estimate to 51 working days.
- Nothing was left behind.

### 2026-12-07: kit updated to 1.22.0

- The kit went from 1.17.0 to 1.20.1, by `update-from-template`. It
  brought the new dashboard in three views (`dashboard.py`), the record
  of changes of scope (`docs/dashboard/scope.tsv`), the split of the
  tokens into building, checking and fixing in `sessions.py`, the
  optional code graph (`scripts/code-graph.sh`, with its line in
  `.gitignore` and its permission in `.claude/settings.json`) and the
  adjustments of five skills.
- `show_cost` became `true`, the new default of the kit: the project
  had the old default, not a choice of its own. `scheme` left
  `config.toml` because the dashboard no longer reads it.
- On the same day the kit went to 1.22.0. It brought the text of the
  MIT licence and the `LICENSE.txt` of each adapted skill, with the
  copyright lines in `REUSE.toml`; the optional cross review by another
  provider (`scripts/review.py cross`, turned off in
  `docs/review.toml`); and the Pi and OpenCode extensions that give the
  state and the review gate.
- No decision of the project conflicted with the update, and nothing
  was left behind.

### 2026-12-02: planning

- Kit 1.17.0 was installed and analysed piece by piece; the inventory
  of what changes was written, with six phases in the roadmap.
- The target was decided (D-001) and the decisions D-004 to D-012 were
  assumed, waiting for confirmation.
- Nothing was left behind.

## Decisions, with their reasons and consequences

### D-046: no contact in the team file (2026-12-08)

**Decision.** `docs/team.toml` holds no contact information of a
person. A member is a handle, a language and a time zone; `team.py
check` refuses any other field. It replaces D-042.

**Why.** Brahm: "por segurança eu prefiro não expor nenhuma informação
de contato".

**What followed.** `team.py who` no longer compares git's `user.email`:
the session is the member named by `COOP_KIT_MEMBER`, or the login of
the service's CLI. The `email` line left the template's `team.toml`.

**Consequences.** A collaborator who is neither signed in to the
service's CLI nor sets `COOP_KIT_MEMBER` is not known to the scripts;
`team.py who` says which of the two to do. No project had an e-mail in
its file yet, so nothing is migrated.

D-043 and D-045 were confirmed by Brahm on the same day.

### D-045: the name of a branch (2026-12-08, assumed)

**Decision.** The CI checks only that a branch is not `main` and is
written in lower case letters, digits, `.`, `_`, `-` and `/`. A prefix
per person or per item is left to the team.

**Why.** S-008 asks for a convention of branch, and the plan names
none. A prefix the kit imposed would clash with the names that cloud
sessions and services give (`claude/...`, `patch-1`), while the
characters keep the names safe in a shell and readable in a list.

**Consequences.** `check-pr.py` refuses capitals, spaces and `main`.
A team that wants `ana/` or `s-012-` writes it in its working
agreements (S3). Brahm confirms or replaces this.

### D-044: the local review gate keeps refusing (2026-12-08)

**Decision.** The hooks of the agents keep refusing `gh pr create` and
`gh pr ready` while the change has no code review recorded. The step of
`checks.yml` that fails such a pull request is the guarantee D-012
asks for.

**Why.** S-005 and D-012 said the local hooks only warn. In Claude Code
a hook that lets the command through shows nothing to the agent, so a
warning there would be the same as no gate, and the agent would learn
of the missing review only when the CI failed. Brahm chose to keep the
refusal, which was the recommendation.

**Consequences.** D-012 holds for the guarantee: the CI decides. The
review gate is the one local hook that still blocks. S-005 is done.

### D-043: "owner" means the leader (2026-12-07, assumed)

**Decision.** The rules and the skills keep the word "owner". One
sentence at the top of the template's `AGENTS.md` and of the user-level
rules says that the owner is the leader of `docs/team.toml` and that a
report goes to whoever asked for the work.

**Why.** S-001 asks that "owner" become the leader or whoever asked. The
word is in 67 files of the template, and with one
collaborator it is still right. One sentence says it at no cost per
session; a rename would touch all of them and grow the
`AGENTS.md` that every session reads, which is already at its limit of
12,000 bytes.

**Consequences.** The intro of the template's `AGENTS.md` was shortened
to make room. S-022 (S2) writes the team section and can name the
leader where a rule needs it. Brahm confirms or replaces this.

### D-042: a member's e-mail (2026-12-07, assumed)

**Decision.** A member of `docs/team.toml` may give an `email`, git's
`user.email`. It is the third way to know who the collaborator of a
session is.

**Why.** The plan names the git e-mail as the last way, but its
`team.toml` had no field to compare it with.

**Consequences.** `team.py who` tries `COOP_KIT_MEMBER`, then the login
of the service's CLI, then the e-mail, ignoring case. The field is
optional. Brahm confirms or replaces this.

### D-041: the version before 1.0.0 (2026-12-07)

**Decision.** One minor version per phase: the changes of a phase go
under the next minor version, unreleased, and it gets its date when the
phase closes. K0 closes as 0.1.0, S0 builds 0.2.0, and 1.0.0 stays the
release after the pilot.

**Why.** The audit of K0 found that with every change at 0.1.0 a
project made earlier is never told that something newer exists. Brahm
chose the step per phase, which was the recommendation.

**Consequences.** The first change of S0 opens "Changes in 0.2.0
(unreleased)" in `HISTORY.md` and sets `docs/kit.md` of the template to
0.2.0. B-004 is done.

### D-040: a fork of the original (2026-12-07)

**Decision.** Project Kit Co-op is a fork of the original at 1.23.1. Its
files are its own from then on, no new version of the original is
taken, and nothing goes back to it as a routine. It replaces D-034,
whose import into the mould of the original stays as it was done.

**Why.** Brahm's words: "the Co-op kit is a fork of the original; there
is no need to keep its code pure from now on; what we wanted from it has
already been taken".

**Consequences.** `docs/upstream.md` becomes the record of the fork: the
routine to take a new version is gone, and a change to a file that came
from the original no longer needs a row there. S-077 ran once (1.23.0
and 1.23.1) and is not run again. The plan's section on following the
original no longer applies. The branch `upstream/project-kit` stays, as
the record of what was imported. The section "Two kits" of `AGENTS.md`
was cut to match.

### D-039: the rules of the user when both kits are on one machine (2026-12-08)

**Decision.** When the original's rules are in a file of the user, the
Co-op kit takes its own out of it, does not add its skills, and counts
the defaults of either kit. Assumed, not contested.

**Why.** The plan says the rules are written once when both kits are
present, and does not say whose. The original's installer writes its
block again on every run and cannot be changed from here, so the only
copy that stays put is the original's. The rules of both are nearly
the same at 0.1.0. The defaults are the user's own text, so neither
kit's block is ever taken out.

**Consequences.** A project made from either kit carries its own rules
and skills, so this touches only projects made from neither. When the
Co-op kit's user rules come to differ from the original's (a phase of
the team), this decision is read again. Brahm confirmed it when K0
closed.

### D-038: the plan approved (2026-12-07)

**Decision.** The plan is approved for development. The approved state
is the first commit of `main` in brahm/project-kit-co-op, and phase K0
starts.

**Why.** Brahm's words: "plan approved, you can start implementing".
It fulfils and replaces D-036, which held every pull request and
version until this approval.

**What followed.** The work moved to the new repository and is changed
through pull requests from then on.

**Consequences.** None for the estimate.

### D-037: the licence (2026-12-07)

**Decision.** The kit is under the MIT licence, the same as the
original Project Kit.

**Why.** Brahm chose it when asked. The original is MIT and theirs, and
with the same licence fixes and improvements move between the two kits
in both directions with no licence question.

**What followed.** Item S-075 changes the headers of the files of this
project, which say Apache-2.0, in phase K0. The skills adapted from
other projects keep the licence each one came with.

**Consequences.** None for the estimate: the item was already in K0.
The Apache-2.0 headers were the default of the template, accepted on
2026-12-02 without asking, and the question was asked this time because
of lesson L-001.

### D-036: nothing is opened before the plan is approved (2026-12-07)

**Decision.** No pull request and no version is opened until Brahm
approves the plan for development.

**Why.** Brahm's words: "do not open any pull request or version until
the plan is approved for development". The new repository was created
to start clean.

**What followed.** The plan is shown for review in the conversation.
The work stays in the first repository and in the files of the project
until the approval.

**Consequences.** The checks of the CI do not run on the plan until
then. They ran on the machine.

### D-034 and D-035: the choices assumed for the separate kit (2026-12-07)

**Decision.** The repository takes the mould of the original, the
source of Project Kit 1.22.0 comes in as one commit on a branch that
follows the original, and the records of this project stay at the root
(D-034). The Co-op kit installs beside the original, with its own
command, folder, variables and markers, and its own version from 0.1.0
(D-035).

**Why.** D-034: a branch with one commit per version of the original
lets git merge each new version, and leaves out 50 commits whose
messages cite pull requests of another repository. D-035: a person can
have a solo project on the original and a team project on the Co-op
kit, and sharing a folder or a command would make one kit overwrite the
other.

**What followed.** Phase K0 and the items S-038 and S-072 to S-077.

**Consequences.** Every new version of the original is a merge to
review. Brahm confirmed D-035 when K0 closed and replaced D-034 by D-040:
the Co-op kit is a fork, and no longer takes the original's versions.

### D-033: the name and the repository (2026-12-07)

**Decision.** The project is named Project Kit Co-op, with no
Portuguese version of the name, and lives in a new repository,
brahm/project-kit-co-op, which starts with no history of versions or
pull requests.

**Why.** Brahm first wrote "change the name of the project to Project
Kit for Crews; in the Portuguese version it can be called Project Kit
para Equipes", and renamed the first repository to
brahm/project-kit-for-crews. Sixteen minutes later: "let us change the
name of the project to Project Kit Co-op, with no Portuguese version; I
created and configured a new repository for the project, to zero the
history of versions and pull requests, called brahm/project-kit-co-op".

**What followed.** The name changed in every record. The plan and the
inventory got file names that do not carry the name of the project.

**Consequences.** The first repository keeps the earlier history: kit
1.17.0 on `main`, the closed pull request 1 and the branch of the plan.
The prototype of the dashboard lives in a branch of that repository and
goes to the new one with the approved plan.

### D-032: the language of the repository (2026-12-07)

**Decision.** The repository is in en-US with a Portuguese version, in
the same mould as the original Project Kit.

**Why.** Brahm's words: "this repository stays in en-US with a
Portuguese version, in the same mould as the original Project Kit". It
replaces D-010, which I had assumed: a repository in pt-BR, translated
when taken to the original.

**What followed.** The plan, the inventory, the decisions, this log,
the goals, the roadmap, the glossary and HISTORY.md were translated.
`LEIA-ME.md` came in beside `README.md`. Reports to Brahm and the
dashboard stay in Portuguese.

**Consequences.** About a thousand lines translated. The Portuguese
copy of the plan goes with each report and is not kept in the
repository, so that the plan has one source.

### D-031: who pays the automatic review (2026-12-07)

**Decision.** The team defines it. With one developer it is their
account. When more developers join, the team decides whose account is
used.

**Why.** Brahm's words: "this needs to be defined by the team: when
there is only one developer it is their account; when more developers
join, the team decides whose account is used for this". It replaces
D-009, which I had assumed: an API key of the organisation.

**What followed.** Item S-034 was rewritten and moved from S6 to S3,
where a collaborator joins. The account is on record in `team.toml`,
and changing it asks for the agreement of all.

**Consequences.** No organisation and no API key is required to start.

### D-030: a kit of its own (2026-12-07)

**Decision.** The target is Project Kit Co-op, a kit separate from the
original Project Kit.

**Why.** Brahm's words: "let us create a separate kit, because it would
add to the original kit much complexity that solo developers do not
need". It replaces D-004, which I had assumed, and D-001, which named
the target as a team mode of the original.

**What followed.** The repository becomes the source of a kit. Nine items
entered (S-072 to S-079 and S-081) and S-038, the separate kit, came
back from out of scope. The team section of `AGENTS.md` is always
present, because a solo project has the original (S-022).

**Consequences.** Twelve working days more in the estimate, and a merge
to review at each new version of the original.

### The decisions Brahm confirmed (2026-12-07)

**Decision.** D-011, D-012, D-017 to D-022 and D-025 to D-028 became
`Current`. Brahm sent back the list with each one as it was written.
The order of the phases stays: the agreement before the division of the
work.

**What followed.** D-011 and D-012 are recorded in the words Brahm
confirmed, which name the branches and the repository service where the
first text named GitHub.

### D-029: the form of the distribution on the dashboard (2026-12-07)

**Decision.** In the Distribution view of the team dashboard, the
agent's suggestion stays on top and the board per person below.

**Why.** The question was how the dashboard distributes the tasks among
the collaborators. The prototype of the branch
`prototype/painel-do-time` showed three forms: the board per person,
the flow per front and the agent's suggestion. Brahm chose to join the
third and the first. It is the one that asks the least of the leader
and still shows the load of each person.

**What followed.** Item S-067 came to describe that form, and the
prototype gained it as variant D. The branch of the prototype stays as
the source of the decision and does not enter `main`.

**Consequences.** The flow per front does not enter the dashboard.
Where the work is stuck stays visible in "Now in the team" and in the
wait of the proposals.

### D-025 to D-028: the choices assumed when the plan was read again (2026-12-07)

**Decision.** The distribution of the work is a record of the project,
in the columns `owner` and `depends` of the inventory (D-025). The
dashboard acts in two levels and keeps no state of its own (D-026). No
outside coordination tool becomes a dependency (D-027). Capacity is
declared, a spent quota is a notice from the collaborator, and quality
is counted per agent (D-028).

**Why.** D-025: without a record the division is agreed by word of
mouth, and the kit cannot work out what is ready to start. D-026: a
service token in the browser is a risk an amateur does not notice, and
a native board would ask for one issue per item on three services.
D-027: the tools that exist coordinate several agents of one person,
and adopting one would bring a second record of the work. D-028:
reading a provider's quota would require the credential of each
collaborator.

**What followed.** D-025 narrows D-011 without replacing it: who will
do each item becomes a record, and what is in progress right now stays
in the branch and the PR. Items S-070 and S-071 keep what stayed out.

**Consequences.** The inventory changes format in phase S1. The local
dashboard only exists where there is a browser on the collaborator's
machine. Brahm confirmed the four on the same day.

### D-024: the purpose (2026-12-07)

**Decision.** The kit empowers amateurs and solo programmers in
building software. The version for squads coordinates a large project
so that several collaborators divide the work, each on their own
account, and reach a result faster.

**Why.** They are Brahm's words, said so that the plan was judged by
them.

**What followed.** The plan took care that work in parallel did not
break the project and did not take care of dividing it. The breaking of
the phase into parallel items, the distribution, the capacity and the
team dashboard came in (S-062 to S-069).

**Consequences.** Eleven working days more in the estimate. Every item
of the plan is now justified by helping to divide the work or by
stopping the division from breaking the project.

### D-023: three adjustments to the agreement (2026-12-07)

**Decision.** The leader has an agreed time to answer a proposal, and
after it the author seeks the agreement of the others. The dashboard
measures the wait of the proposals and warns when it asks for a looser
policy. A check that fails repeatedly in the PRs of the same agent or
model becomes a lesson and a guard.

**Why.** Brahm asked how I would handle the two points where I
disagreed with the request, the cost of requiring the agreement and the
distance between using the kit and the agent following the kit, and
accepted the answer: "you can take it to the plan".

**What followed.** Items S-059, S-060 and S-061.

**Consequences.** Two working days more in the estimate.

### D-017 to D-022: the choices assumed (2026-12-07)

**Decision.** The kit behaves by the size of the team, with no mode to
turn on (D-017). The agreement is the approval of the PR, verified in
the CI against the policy of the base branch (D-018). Rule 3 keeps
three levels (D-019). GitLab and Gitea stay, with Gitea depending on
the automatic review (D-020). Sessions are recorded per person (D-021).
Several collaborators require git and a remote (D-022).

**Why.** An explicit mode would force the records to be migrated when
the team grows, which D-015 wants to avoid. The approval of the PR
already exists on the three services and leaves the record of who
approved out of the files that conflict. The cost view of the dashboard
of 1.22.0 depends on the sessions, and taking them out of the
repository, as D-008 said, would empty it.

**What followed.** Brahm confirmed the six on the same day.

### D-013 to D-016: what Brahm decided (2026-12-07)

**Decision.** A change of scope, or something new or different, is
propagated to the others and only holds with the agreement of the
leader or of the other collaborators (D-013). Everyone uses the kit and
has the same controls (D-014). The project starts with one collaborator
and grows, or starts with several (D-015). GitHub, GitLab and Gitea are
the services considered, and whatever breaks much of what exists on
GitHub leaves (D-016).

**Why.** In Brahm's words: "make sure that when a collaborator changes
a scope or creates something new or different, this is propagated among
the others and that there is an agreement of a leader or of the other
collaborators"; "you can consider that all collaborators use the
project kit"; "the kit for squads must support starting a project with
a single collaborator and adding new collaborators over time, or
starting with several"; "consider github, gitlab and gitea".

**What followed.** The phases S2 (agreement and propagation) and S3
(growth and coordination), the GitLab and Gitea backends, and 17 new
items (S-040 to S-056).

**Consequences.** Seventeen working days more in the estimate; about
eight of them belong to the two new services.

### D-004 to D-012: the choices assumed (2026-12-02)

**Decision.** A team mode in the same kit (D-004), squads of 2 to 8
(D-005), one decider and area owners (D-006), GitHub with rulesets
(D-007), opt-in session metrics (D-008), review paid by the
organisation (D-009), repository in pt-BR (D-010), live state on GitHub
(D-011), the CI as the authority (D-012).

**Why.** In short: a second kit would diverge from the first; a file
committed per claim would require writing on main every hour; a local
hook does not protect whoever does not have it.

**What followed.** All waited for Brahm's confirmation. By 2026-12-07
seven of the nine had been replaced, four of them by Brahm's own
decisions, and D-011 and D-012 had been confirmed.

### D-001: the target (2026-12-02)

**Decision.** The team mode of Project Kit, done when the inventory of
the plan is built and validated in a pilot.

**Why.** Brahm's request: today's kit assumes one person, one agent and
one repository.

**What followed.** The inventory S-001 to S-039 and the phases S0 to
S5. Replaced by D-030 on 2026-12-07.

## What changed direction, and what it cost

Decisions that replaced earlier ones, and the rework each caused.

- **D-042 by D-046 (2026-12-08).** The e-mail of a member, assumed in
  S0, left before any project used it. It cost a few lines of `team.py`,
  its test and the spec.
- **D-004 and D-001 by D-030 (2026-12-07).** The team mode inside the
  original became a kit of its own. I had assumed the opposite on
  2026-12-02 and built the plan on it for five days. It cost a new
  phase, twelve working days in the estimate and this revision of the
  plan.
- **D-010 by D-032 (2026-12-07).** The repository went from Portuguese
  to English. It cost the translation of every record.
- **D-009 by D-031 (2026-12-07).** The organisation's API key gave way
  to the account the team chooses. It cost one item rewritten.
- **The name (2026-12-07).** The project was project-kit-for-squads,
  then Project Kit for Crews for sixteen minutes, then Project Kit
  Co-op in a new repository. It cost two rounds of renaming, and the
  file names stopped carrying the name.
- **D-006 by D-013 (2026-12-07).** The model of one product decider and
  owners per technical area left before it was built: Brahm described a
  leader and collaborators. It cost rewriting the section of roles of
  the plan.
- **D-005 by D-017 (2026-12-07).** "From 2 to 8 people" became "from 1
  to 8", because the project can start with one collaborator (D-015).
- **D-007 by D-020 (2026-12-07).** The requirement of GitHub with
  rulesets gave way to the guarantee each of the three services offers
  (D-016).
- **D-008 by D-021 (2026-12-07).** The sessions come back to the
  repository, per person, to keep the cost view of the dashboard.

## Where the project stands, and what comes next

On 2026-12-07 the plan is approved (D-038) and phase K0, the base of
the kit, is in progress in brahm/project-kit-co-op.

## Keeping this log

This log is one of the documents updated throughout the project, with the
inventory, the backlog register, the dashboard and HISTORY.md.

1. At the end of each set of tasks, add an entry to the timeline: the
   date, what was delivered with its pull requests, and what was left
   undone and where it went. Add the same changes, one short line each, to
   [HISTORY.md](../HISTORY.md).
2. When the owner takes a decision, or one is replaced, add it to
   [decisions.md](decisions.md) first, then here with its reason, in the
   owner's words where they exist, and its consequences. Never rewrite an
   old entry to fit a new decision: add the new one and say what it
   replaced.
3. When a consequence only shows later (an estimate missed, a decision
   that cost rework), add it to the decision it belongs to and to "What
   changed direction".
4. Keep the numbers dated.
