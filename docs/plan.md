# Project Kit Co-op: the plan

*Revised on 2026-12-07 on Project Kit 1.22.0
(<https://github.com/brahm/project-kit>). It replaces the analysis of
2026-12-02, made on 1.17.0. The decisions cited (D-nnn) are in
[decisions.md](decisions.md) and the items (S-nnn) in the
[inventory](inventory/main.tsv).*

## Summary

Project Kit Co-op exists to coordinate a large project, so that
several collaborators divide the work, each on their own account, and
reach the result faster (D-024). It is a kit of its own, made from
Project Kit 1.22.0 (D-030). The plan changes the original in eight
points and keeps the rest as it is.

1. **A kit of its own.** The original stays the kit of one person. A
   new repository becomes the source of the Co-op kit, in the mould of
   the original, takes each new version of it by merge, and moves a
   project from one kit to the other (D-030, D-033, D-034).
2. **The team grows without a migration.** Every project has a
   `docs/team.toml`. With one collaborator the kit acts as the original
   does today. From the second on, the agreement applies. There is no
   mode to turn on, and the records have the same format in both cases
   (D-015, D-017).
3. **A change of scope, or something new or different, only enters with
   the agreement** of the leader or of the other collaborators (D-013).
   The agreement is the approval of the pull request, verified by a
   check in the CI. `main` only holds what was agreed.
4. **What was agreed reaches everyone.** The agent of each collaborator
   shows, at the start of the session, what changed since the last time
   and what that touches in their work. An open PR that the change
   affects is warned and does not enter without syncing.
5. **The records stop conflicting.** Today every PR writes in the same
   files, with sequential ids. The `scope.tsv` of 1.22.0 made it worse:
   it keeps the total of items, and two parallel PRs record wrong
   totals.
6. **The guarantee stays in the CI and in the protection of `main`**, on
   GitHub, GitLab or Gitea (D-016). The last two stay as options, with
   the losses listed
   [below](#repository-services-github-gitlab-and-gitea).
7. **The kit divides and distributes the work.** Each phase is broken
   into items that move at the same time, with the dependencies between
   them. The leader distributes with the agent's suggestion, each person
   opens the session by their own queue, and the work changes hands when
   someone runs out of quota (D-025, D-028).
8. **The dashboard becomes the team's, and acts.** It shows who is on
   what and who takes what. Published, each action becomes a sentence
   for the agent; opened on the collaborator's machine, it applies the
   action through the git of whoever opened it (D-026). The form of the
   distribution was chosen on a [clickable prototype](#the-prototype)
   (D-029).

The plan has 76 items in nine phases, about 76 working days. That is 14
days more than the previous version of this plan: seven for the base of
the separate kit, two to move a project from the original, three for the
landing page and the release, and two for a team scenario in the test
suite, which the plan lacked.

## What changed since the first analysis

| Source | What changed in the plan |
| --- | --- |
| You, on 2026-12-07 | All collaborators use the kit (D-014). A change of scope is propagated and needs the agreement of the leader or of the others (D-013). The project starts with one and grows, or starts with several (D-015). GitHub, GitLab and Gitea are the services considered (D-016) |
| You, later on 2026-12-07 | The purpose of the two versions (D-024), and the request to judge the plan by it, to look for what already exists and to take the dashboard to a project of several collaborators, with actions |
| You, at the end of 2026-12-07 | The version for teams is a separate kit (D-030), named Project Kit Co-op, in a new repository with no history (D-033). The team decides whose account pays the automatic review (D-031). The repository is in English with a Portuguese version (D-032). No pull request and no version before you approve this plan for development (D-036). The licence is MIT, as the original (D-037). You confirmed the other decisions I had assumed, and the order of the phases |
| Kit 1.22.0 | Scope ledger (`docs/dashboard/scope.tsv`) with the price of each change; `install.sh detect`; cross review by another provider (`docs/review.toml`); Pi extension and OpenCode plugin; code graph; dashboard in three views; installation without git and in the files of a Claude Project |
| My corrections | The model "product decider and area owners" (D-006) leaves: you described a leader and collaborators. I withdraw the recommendation of `merge=union`: the merge happens on the server of the service and, as far as I know, that attribute is not applied there. The risk of symlinks and of CRLF on Windows is smaller than I said, because the kit only runs in WSL |

The scope ledger is the best news of 1.22.0 for this plan. The kit
already detects a change of scope with a check and already asks for its
price in days. What is missing is who proposed it, who agreed, and
making that hold with more than one person.

## A kit of its own

On 2026-12-07 you decided that the version for teams is a kit separate
from the original (D-030): team support would add to the original a
complexity that solo developers do not need. Project Kit stays the kit
of one person. Project Kit Co-op is the kit of a project divided among
several. The name has no Portuguese version (D-033).

| | Project Kit, the original | Project Kit Co-op |
| --- | --- | --- |
| For whom | One person and their agent | 1 to 8 collaborators, each with their agent and their account |
| Who decides | The owner | The leader or the others, by the policy of the team |
| Records | One table per record, edited by every change | Formats that merge without conflict |
| Guarantee | Local hooks and the CI | The CI and the protection of `main` |
| Repository | brahm/project-kit | brahm/project-kit-co-op |

A project of one person that expects to grow can start on the Co-op kit:
with one collaborator it behaves like the original (D-017). A project
that is already on the original [moves over](#moving-a-project-from-the-original).

### The repository, in the mould of the original

The kit lives in a new repository, brahm/project-kit-co-op, which you
created on 2026-12-07 so that it starts with no history of versions or
pull requests (D-033). Nothing goes into it before you approve this
plan for development: no pull request and no version (D-036). Its first
commit will be the approved state of this project: the installed kit,
this plan and the records.

That state is a project made with the kit. To be a kit the repository
needs the source of one. It takes the form of the original, and keeps
what it already has (D-034).

| Path | What it is | In the Co-op kit |
| --- | --- | --- |
| `project-template/` | The product: the rules, the skills, the scripts, the records and the CI of a project | Imported, then changed by the phases S0 to S6 |
| `install.sh` | Installs the kit in a new project or in one under way | Imported. It gains the team, `join`, `member`, `migrate` and the other services |
| `user-level/` | The rules and the defaults of a person, for all their projects | Imported. It lives beside that of the original |
| `desktop/` | The project instructions and the skill zips for the chat apps | Imported. It gains the role of collaborator (S-053) |
| `tools/` | `build-kit.py`, `build-site.py` and the test suite, `test-kit.sh` | Imported. The test suite gains the team scenario (S-080) |
| `site/`, `assets/` | The landing page in Portuguese and English, and the logo | Imported. Rewritten for the Co-op kit before the release (S-079) |
| `README.md` and `LEIA-ME.md`, `INSTALL.md` and `INSTALACAO.md`, `OTHER-MODELS.md` and `OUTROS-MODELOS.md`, `INSTALL-AGENT.md` | The manuals, in English and in Portuguese | Imported and renamed (S-076). Each phase updates them |
| `docs/`, `scripts/` and `AGENTS.md` at the root | Not in the original: the records of this project and the kit that runs it | They stay. This project is planned and checked with them |

The original does not run the kit on its own repository. This one does,
and keeps doing it: the plan, the inventory and the decisions live in
the root `docs/`. The root `AGENTS.md` gains the rules for working on
the kit, which the original has: what is the product, one source and
several copies, the test suite before every push (S-074). The kit
installed at the root stays at 1.22.0 of the original until this
repository migrates to its own kit, and that migration is the test of
item S-078.

### The import

The source comes in as one commit, the files of the original at 1.22.0,
on a branch that follows the original (S-038). That branch is merged
into `main`. Each new version of the original becomes one more commit
on that branch and one more merge, and git only stops where both kits
changed the same lines. The 50 commits of the original stay out: their
messages cite pull requests of the other repository, which here would
point to the wrong place, and you asked for a history that starts
clean. Seven paths exist in both repositories today: `AGENTS.md`,
`CLAUDE.md`, `README.md`, `HISTORY.md`, `.gitignore`,
`.github/CODEOWNERS` and `.github/workflows/review.yml`. The import
settles each of them by a written rule. I compared the two trees on
2026-12-07 and did not run the merge.

### Following the original, and giving back

*Replaced on 2026-12-07 by D-040: the Co-op kit is a fork of the
original at 1.23.1 and no longer takes its versions. The routine below
ran once, for 1.23.0 and 1.23.1.*

The original keeps moving: it went from 1.17.0 to 1.22.0 during the
five days of this plan. The Co-op kit takes each new version (S-077).

1. A new version of the original is one commit on the branch that
   follows it and one merge, in one pull request.
2. The Co-op kit changes the shared files as little as it can. What is
   new goes in new files: `team.py`, `forge.py`, `records.py`, the new
   skills. Each shared file that had to change is listed in
   `docs/upstream.md` with the reason, so that whoever solves a conflict
   knows what to keep.
3. The test suite is the gate. The merge only enters with
   `tools/test-kit.sh` passing.
4. In the other direction, a fix or an improvement that also serves a
   solo developer goes to the original as a pull request and comes back
   in the next merge.

This cost repeats: every version of the original is a merge to review.
The version numbers are separate. The Co-op kit starts at 0.1.0 and
reaches 1.0.0 at the release after the pilot, and `docs/kit.md` says
which version of the original it stands on (D-035).

### Both kits on one machine

A person can have a solo project on the original and a team project on
the Co-op kit. The original keeps its copy in `~/.agent-kit`, installs
the command `agent-kit` and writes its rules between markers in the
files of each agent. The Co-op kit gets its own of each (S-073, D-035).

| | Original | Co-op |
| --- | --- | --- |
| Command | `agent-kit` | `coop-kit` |
| Copy of the kit on the machine | `~/.agent-kit` | `~/.coop-kit` |
| Variables | `AGENT_KIT_*` | `COOP_KIT_*` |
| Markers in the files of the user | `agent-project-kit: ...` | `project-kit-co-op: ...` |
| Adoption branch in a project under way | `agent-kit` | `coop-kit` |
| Source | brahm/project-kit | brahm/project-kit-co-op |

The user-level rules are nearly the same in both kits, so they are
written once when both are present. The installer of one kit refuses to
install over a project of the other and points to the migration.

### Moving a project from the original

D-015 says a project can start with one person and grow. Whoever
started alone most likely started on the original. `coop-kit migrate`
takes that project over (S-078): it swaps the files of the kit, keeps
what the project fitted to itself, converts the records to the formats
that do not conflict (S-050) and leaves the team with one collaborator.
Nothing else changes until the second person joins. The way back is not
planned (S-083), because with one collaborator the Co-op kit already
behaves like the original.

### Language

The repository is in English, with Portuguese versions in the same
mould as the original (D-032): `LEIA-ME.md`, `INSTALACAO.md`,
`OUTROS-MODELOS.md` and the Portuguese landing page. The name of the
kit is the same in both languages. The records of
this project (this plan, the inventory, the decisions, the log) were
translated to English on 2026-12-07. Reports to you and the dashboard
stay in Portuguese, and a Portuguese copy of this plan goes with each
report that asks for your review.

### The licence

The kit is under the MIT licence, the same as the original (D-037),
which you chose on 2026-12-07. Code then moves between the two kits in
both directions with no licence question. The files written for this
project said Apache-2.0, the default the template offered, which I had
accepted on 2026-12-02 without asking you; their headers became MIT on
2026-12-07 (S-075). The skills adapted from other projects keep
the licence each one came with.

### What changes in each part of the original

| Part of the original | What happens to it | Items |
| --- | --- | --- |
| The rules: the `AGENTS.md` of the template and its copies for the user and for the desktop | Rule 3 gains the three levels of a team, "owner" becomes the leader or whoever asked, and a team section of at most fifteen lines comes in | S-001, S-022 |
| The 22 skills | Twelve change and ten are new. The others stay | In [the list of skills](#skills-new-and-changed) |
| `status.py` | Shows the team, the queue of the person and what was agreed since the last session | S-020, S-044 |
| `dashboard.py` | One page for the team, the Distribution view, the local mode, sessions per person | S-014, S-046, S-060, S-066 to S-069 |
| `check-records.py`, `check-docs.py`, `check-backlog.py` | Know the new formats, the owner and the dependencies, and stop asking for `--record` in the PR | S-013, S-043, S-062 |
| `review.py` and the review gate | The gate becomes a required check in the CI. The cross review counts the agent of a colleague | S-005, S-052 |
| `sessions.py` | One file per person | S-014 |
| `setup-github.sh` | Gives way to `forge.py`, with one backend per service | S-003, S-048, S-054, S-055 |
| `brain.py`, `security.py`, `ponytail.py`, `code-graph.sh` | Stay as they are. The notes of the brain gain an owner | S-015 |
| New scripts | `team.py`, `forge.py`, `records.py`, `ids.py`, `fragments.py`, `overlap.py` | S-002, S-010, S-011, S-012, S-018, S-048 |
| The records of a project, in `docs/` | New formats for the decisions, the log, HISTORY, the scope ledger and the sessions. `team.toml`, `working-agreements.md` and `contracts/` are new | S-001, S-009, S-011, S-021, S-024, S-043 |
| The workflows: `checks.yml`, `dashboard.yml`, `review.yml` | Gain the Agreement check, the review gate, the job after the merge and the data branch. GitLab and Gitea get their equivalents | S-005, S-013, S-041, S-045, S-054, S-055 |
| The files of each agent: the hooks of Claude Code, the Pi extension, the OpenCode plugin and the others | Show the team and the proposals, and apply the same gates | S-007, S-051 |
| `install.sh` and `init-project.sh` | Ask for the team, gain `join`, `member`, `migrate`, `gitlab` and `gitea`, and live beside the original | S-004, S-029, S-049, S-073, S-078 |
| `user-level/` | Written once when both kits are present. Personal files never go against the project | S-031, S-073 |
| `desktop/` | The role of collaborator, and the zips rebuilt | S-053, S-074 |
| `tools/` | The test suite gains the team scenario, and the site builder the guide of a team | S-074, S-079, S-080 |
| `site/`, the manuals, `HISTORY.md`, `docs/kit.md` | The name, the version and the text of the Co-op kit, in both languages | S-072, S-076, S-079 |

## The team: from one collaborator to several

`docs/team.toml` is the source of who is in the project. It follows the
kit's habit of keeping settings in TOML (`config.toml`, `review.toml`),
which the scripts read without parsing Markdown tables.

```toml
leader = "brahm"

[[member]]
handle = "brahm"                  # the login on the repository service
language = "pt-BR"                # language of the reports of this person's agent
timezone = "America/Sao_Paulo"

[[member]]
handle = "ana"
language = "en"
timezone = "Europe/Lisbon"

[agreement]                       # who gives the agreement, per class of change
scope = "leader or all"
decision = "leader or all"
plan = "leader or all"
architecture = "leader or all"
rules = "leader"
review_account = "all"
dependency = "peers:1"
assumed = "peers:1"
proposal_days = 2                 # above this price, a change of scope goes first as a proposal
response_days = 1                 # working days the leader has to answer a proposal
stale_days = 2                    # the wait from which a proposal counts as stalled
```

How to read the policy: `leader` is the leader, who also counts when
they are the author; `all` is all the other collaborators, the leader left out once a policy that names the leader is past `response_days` (D-048); `majority`
is most of them; `peers:N` is any N others. The author never counts as
a peer. Besides the agreement, every PR of a team of two or more gets
the approval of another person, which the protection of `main`
requires. So even a change of scope made by the leader passes before
someone's eyes.

`response_days` is the time agreed for the leader to answer (S-059).
After it, the check and `status.py` guide the author to seek the
agreement of the others, which the policy `leader or all` already
accepts. In a class that only accepts the leader, the proposal shows as
late for them.

| Situation | How it works |
| --- | --- |
| One collaborator | The leader is always the author, so every policy is satisfied. The kit acts like the original 1.22.0: the decision is recorded, and the protection of `main` requires no approval |
| The second one joins | The leader runs `coop-kit member add ana`, which opens a PR with the new line (rules class). After the merge, the protection of `main` is applied again with one required approval. No record changes format |
| Starting with several | `install.sh new --leader brahm --member ana --member joao` writes the whole file and applies the team protection |
| A new collaborator on a machine | `coop-kit` in a clone that already has the kit detects the situation and follows the `join` plan: hooks, links of the skills, CLI of the service, personal defaults. It touches no versioned file |
| Someone leaves, or the leader changes | `coop-kit member remove`, or a PR that changes `leader`. A change of leader asks for the agreement of all |

Who the collaborator of a session is: the variable `COOP_KIT_MEMBER`,
otherwise the login of the service's CLI, otherwise the git e-mail
compared with `team.toml`. This matters in cloud sessions, where there
is no personal configuration.

## The purpose, and what it changes in the plan

On 2026-12-07 you said what each version is for (D-024). The kit gives
amateurs and solo programmers the power to build software. The version
for teams coordinates a large project so that several collaborators
divide the work, each on their own account (Pro, Max or another
provider's), and reach the result faster.

Read by that purpose, the plan was incomplete. It took care that work
in parallel did not break the project: agreement, propagation, records
without conflict. It did not take care of dividing the work, which is
where the speed comes from. The purpose brings three consequences.

1. **Dividing well comes before coordinating.** If the items depend too
   much on one another, four people wait in a queue and deliver as one.
2. **The capacity of each one is their account.** A subscription has a
   quota, and it ends in the middle of the week. The kit has to know
   how many days each person has and when someone ran out of quota, so
   that the work changes hands and does not stop.
3. **The collaborator is an amateur or a solo programmer, and did not
   come to learn process.** Everything the plan requires has to fit in
   one sentence said to the agent or in one click on the dashboard.
   Branch, PR, agreement and sync still exist, done by the agent.

| What the purpose asks | What the plan already had | What comes in now |
| --- | --- | --- |
| Break a large project into parts that move at the same time | The fronts of the inventory, the patterns of parallel work (S-026), the contracts (S-024) | The skill `split-work` and the column `depends` (S-062, S-063) |
| Know who does what before starting | The claim by the branch and the draft PR (S-016) | The column `owner` and the distribution by the leader, with a suggestion (S-062, S-064) |
| Each one working on their account, with their quota | Sessions per person (S-014), the automatic review paid apart (S-034) | Declared capacity and the notice of absence or of a spent quota (S-065) |
| Not stopping when someone stops | The handoff (S-019) | Suggested redistribution and the stalled claim in sight (S-064, S-020) |
| See the team and act without knowing git | "Your turn" per person (S-046) | The team dashboard, with actions (S-066 to S-068) |
| Know whether dividing is paying off | The wait of the proposals measured (S-060) | The pace of the team and the waiting times (S-069) |

The agreement and the propagation stay as they are. They are what lets
four agents write in the same repository without one undoing what
another agreed.

## How the work is divided and distributed

### Breaking the phase

At the start of each phase with more than one collaborator, the skill
`split-work` goes over the items of the phase (S-063):

- each item fits one agent session, or a few, and ends in one PR;
- each item says the area of the code it touches, so that `overlap.py`
  (S-018) warns of two items in the same area;
- each item says which items it depends on, in the column `depends`;
- what several fronts use (the data schema, a contract, the
  authentication) comes out first, in few items and with one owner. The
  parallel fronts start when that base is merged.

The documentation of the agent teams of Claude Code gives the same
measure for parallel work: closed units, each with a clear deliverable
and its own set of files, and five or six tasks in each one's queue.

### Distributing

The inventory gains two columns (S-062, D-025): `owner`, who does the
item, and `depends`. With them the kit works out the **ready item**:
one with no open dependency that has no owner, or belongs to whoever
asks.

| Who | What they do | How |
| --- | --- | --- |
| The leader | Distributes the phase, and redistributes when needed | `distribute-work` proposes by front, capacity and dependencies (`team.py suggest`). The leader accepts or changes it, and the distribution becomes a PR of the plan class. The leader's agreement is already given, and the approval of a colleague is still missing, as in every PR. Whoever receives the work can be the one who approves |
| The collaborator | Takes a ready item without an owner, or gives back one of theirs | "Claim item A-017 for me." `claim-work` creates the branch and the draft PR. The owner is recorded in the PR of the item itself |
| The agent of each one | Opens the session by the person's queue | `status.py` shows their next ready item and, with an empty queue, the ready ones without an owner |

The column `owner` does not reopen item S-039, which left committed
claims out. It changes when the work is distributed, a few times per
phase, in a PR. What is in progress right now stays out of the files,
in the branch and the PR (D-011).

**The claim is atomic, with no server.** The branch of an item has a
fixed name, `item/S-012`, and its first commit is the claim. Whoever
tries to claim the same item later is refused by git itself, because
the branch already exists with another history. The idea comes from
agent-sync, described
[below](#what-already-exists-and-what-is-worth-taking). Handing the
item over becomes going on in the same branch. I did not test this on
the three services: it is git behaviour, but a push rule of the service
can interfere.

### Capacity and quota

Each collaborator declares in `team.toml` how many days a week they
have and which agent they use (S-065, D-028). The kit reads no quota
and no invoice of any provider. When the quota ends, the collaborator
tells the agent "I am out of quota until Thursday", and `team.py away`
pushes a signal branch, `away/ana`, with the date. It is live state,
like the claim: it goes through no PR and holds at once (D-011). The
leader can mark it for someone who can no longer open the agent. From
then on `status.py` and the dashboard show that person's stalled items
and suggest who to pass them to.

```toml
[[member]]
handle = "ana"
language = "pt-BR"
timezone = "America/Sao_Paulo"
agent = "codex"                   # the agent she uses, for the cross review
days_per_week = 3                 # how much she has for the project

[review]
paid_by = "brahm"                 # whose account pays the automatic review in the CI
```

Each person works on their own account. Nobody shares a login or a
key, and the kit keeps no credential of a collaborator. The one shared
credential is that of the automatic review in the CI, and the team
decides whose account it is (D-031). With one collaborator it is
theirs. When the second joins, `coop-kit member add` asks whose
account will pay, the answer goes in the same PR and needs the
agreement of all, and the person named sets the secret with the
wizard, so that no token passes through a conversation (S-034).

### Controls

| Risk | Control | Where it holds |
| --- | --- | --- |
| Someone piles up items and the others wait | Limit of items in progress per person, in `working-agreements.md`. `claim-work` refuses a claim above the limit | On the machine, and in the leader's `status.py` |
| An item claimed and stalled | A claim with no commit for `stale_days` shows for the leader to free or redistribute | `status.py` and the dashboard |
| Starting what still depends on another | `claim-work` refuses an item with an open dependency. The check refuses a circular dependency | Machine and CI |
| Giving someone more than fits | The suggestion and the dashboard compare the days in hand with the capacity | It only warns, it does not block |
| A weak agent on a hard item | The same checks in the CI for every PR, the review by an agent of another provider (S-052) and the repeated failure that becomes a lesson (S-061) | CI |
| Measuring people and not the process | Consumption per person shows only as load. Quality is counted per agent (D-028) | Dashboard |
| Dividing and getting slower | The dashboard shows what the team delivers beside the waiting time (S-069) | Dashboard |

## How a change gets the agreement and spreads

### Three levels, the same as rule 3

Rule 3 of `AGENTS.md` already separates what belongs to the owner, what
the agent assumes on the record and what is the how. The plan keeps
the three levels and changes who answers.

| Level | In the original | With several collaborators |
| --- | --- | --- |
| Needs agreement | "The owner": goal, scope, conflict with a decision, boundary of the architecture, what costs money or cannot be undone | The agreement of the leader or of the others, by the policy. The agent stops that part, opens the proposal and goes on with the rest |
| Assumed | "You, on the record": a decision `Current (assumed, not contested)`, which the owner confirms later | The approval of the PR that brings the decision confirms it. The check lists the assumed decisions in the comment, so that whoever approves knows what they are confirming |
| The how | "You": code, comments, PR | The normal review of the PR |

### The classes of change

The check does not depend on the agent declaring anything. It
classifies the PR by what the diff touches, compared with the base
branch.

| Class | Detected by | Initial policy |
| --- | --- | --- |
| Scope | A row that enters or leaves the inventory, a changed `scope` or `phase` column, a new row in `scope.tsv`, `docs/goals.md` | The leader, or all the others |
| Decision | A new decision that is not assumed, or a replaced decision | The leader, or all the others |
| Plan | `docs/roadmap.md`, the order and the estimate of the phases, the closing of a phase | The leader, or all the others |
| Architecture and contract | `docs/architecture.md`, `docs/contracts/` | The leader, or all the others |
| Rules of the kit | `AGENTS.md`, the skills, `scripts/`, the CI configuration, the hooks of the agents, `docs/team.toml`, `docs/review.toml` | The leader |
| Account of the automatic review | The field `paid_by` of `docs/team.toml` | All the others: the team decides (D-031) |
| Dependency | The manifest files the project lists | One peer |
| Assumed | A new `assumed` decision | One peer |

Left out on purpose: changing the status of one's own rows, notes of
the Second Brain, lessons with no new rule, deferring an item inside
the same phase. These are propagated but wait for nobody. If
everything new required agreement, the team would stop.

### The path of a change of scope

1. **The agent notices.** `plan-task-set` finds work with no row in the
   inventory, or the collaborator asks for something that changes the
   scope.
2. **It works out the price.** The command of the scope ledger already
   asks for the days (`dashboard.py --scope ... --days N`).
3. **It opens the proposal.** Below `proposal_days`, the new row, the
   decision and the ledger row go in the same PR as the work. Above,
   they go first in a PR of records only: it is read in a minute, and
   the agreement arrives before someone writes two thousand lines in
   the wrong direction.
4. **It goes on with the rest.** The agent continues with what does not
   depend on the proposal, as rule 3 already says.
5. **The `Agreement` check runs.** It reads the policy and the scripts
   from the base branch, so that the PR cannot change its own ruler,
   and compares them with the approvals of the PR. While someone is
   missing, it stays red and says who.
6. **The agreement is given**, with the approval of the PR on the
   service. Whoever asked for changes blocks until they withdraw the
   request.
7. **The PR enters.** `main` now has the row, the decision and the
   price. The dashboard shows who proposed and who approved, read from
   the service.
8. **The work that depended on the proposal** cites its PR. A PR that
   implements a row that is not yet on `main` is itself of the scope
   class and waits for the same agreement.

### How the change reaches the others

| Moment | Who gets to know | Through what |
| --- | --- | --- |
| The proposal is opened | Whoever has to give the agreement | Review request and mention on the service; "Your turn" of the dashboard; notice from `status.py` at the start of the next session of that person's agent |
| The proposal waits | The same people | The age of the proposal shows on the dashboard and in `status.py`. After `response_days`, the author is guided to seek the agreement of the others. It never passes by silence |
| The PR enters | Everyone | The `status.py` of each one lists what was agreed since the last session on that machine and since the base of the current branch |
| Right after the merge | Whoever has an open PR the change touches | A job comments on the affected PR and puts the label `needs-sync` |
| At the sync | The author of the affected PR | `sync-with-main` brings `main`; the checks fail if the PR cites a row that left the scope or a replaced decision |
| At anyone's next task | The agent | `plan-task-set` reads the inventory and the decisions already updated; `brain.py find` finds the notes |

"Since the base of the branch" is what makes this work in a cloud
session, which always starts from a new clone and does not remember the
previous session.

### When the wait becomes a problem

The dashboard measures the wait of each proposal, per class (S-060).
When three or more proposals of the last 30 days waited beyond
`stale_days`, the risk "stalled proposals" shows in the block of risks,
with what to do: raise `proposal_days`, or move a class to `peers:1`.
Both ways out are changes in `team.toml`, of the rules class, and hold
for everyone. The check gains no case-by-case exceptions. The number
three is a starting value, to calibrate in the pilot.

### The limit of this

The propagation guarantees that the agent of each collaborator knows,
and that work done on an old truth does not enter `main`. It does not
guarantee that the person reads. For the person there are the
notification of the service and the dashboard. An agent without hooks,
or a weak model that skips steps, misses the notice at the start of the
session; the check in the CI catches the rest. The kit's own page says
that, without hooks, what is left is the rule and the CI.

When the same required check fails in three PRs written by the same
agent or model in 30 days, `status.py` asks for the skill
`capture-lesson` (S-061). The failure becomes a lesson and a guard, as
the kit already does with a mistake that repeats. The count uses the
`Agent` line of the PR and is per agent and model, never per person.

## How the activities stay coordinated

| Need | Mechanism | Where it works |
| --- | --- | --- |
| Knowing who took what | The branch `item/S-012` pushed to the remote and the draft PR are the signal. Its first commit is the claim. `status.py` lists both | The branch shows with `git ls-remote`, with no service CLI, in the cloud too; the PR needs the CLI |
| Not starting what another already does | `plan-task-set` checks the signals and the open PRs that touch the same inventory rows or the same files (`scripts/overlap.py`) | Every agent, because it is a step of the skill |
| Not working on an old `main` | The skill `sync-with-main`; the protection of `main` requires an up-to-date branch | The three services |
| Handing work over | The skill `handoff-work`: a note in the PR with the state, the next steps and what was not checked | The three services |
| Seeing the team | The [team dashboard](#the-dashboard-for-a-team): who is on what, who takes what, proposals waiting, stalled claims | The same page, one for the team |
| Agreeing on the pace | `docs/working-agreements.md`: size of a PR, time to review, limit of work in progress per person. The time for the leader to answer stays in `team.toml`, because the check reads it | A short text; `status.py` warns whoever passed the limit |

The live state stays out of the files of the repository (D-011). A
file of claims would require writing on `main` every hour.

## Records without conflict

With the protection requiring an up-to-date branch, the conflict is
always solved on the author's machine, by their agent. The plan makes
that mechanical, with a tool that joins the TSVs by the id column
(`scripts/records.py merge`, used by `sync-with-main`). Where a
conflict can be avoided altogether, each entry becomes a file.

| Record | In the original 1.22.0 | With several collaborators |
| --- | --- | --- |
| `docs/decisions.md` | A row at the top of a table, sequential id | One file per decision in `docs/decisions/`, with who proposed it and the PR. The table becomes a generated index |
| `docs/project-log.md` | An entry in the same timeline | One fragment per set of tasks in `docs/log/`. The narrative sections stay with the leader |
| `HISTORY.md` | A line at the top of "Changes since" | One fragment per PR in `changes/`, compiled at the release |
| `docs/inventory/*.tsv` | Status edited, new rows at the end | Still TSV, which the dashboard and `grep` use. It gains the columns `owner` and `depends`. Joined by id; when both sides changed the same row, the join stops and asks for the choice |
| `docs/backlog/deferred.tsv` | Rows at the end | Joined by id; column `owner` with the handle |
| `docs/dashboard/scope.tsv` | Keeps the total of items after the change; the check compares the total with the inventory | Keeps the change, who proposed it and the PR. The check compares the change of the PR with that of the inventory in the same PR. The total is worked out again at the join |
| `docs/dashboard/reviews.tsv` | One row per review | Joined by the reviewed commit and the source |
| `docs/dashboard/sessions.tsv` | One row per session, rewritten at every turn | One file per person in `docs/dashboard/sessions/`, added up on the dashboard; joined by the session id when the same person works on two branches. The team can turn it off (D-021) |
| `history.tsv`, `snapshot.tsv`, `changes.tsv` | Rewritten by `--record` in each PR | Generated by the CI after the merge, on a data branch that only the CI writes. The work branch does not touch them |
| `docs/lessons.md`, security records | A table row | Joined by id |
| `docs/brain/` | One file per note | The same. It is already the right format |
| Ids (`D-`, `B-`, `L-`, `S-`) | The next free number | `scripts/ids.py next` looks at `main` and at the open branches; the check of a repeated id runs on the result of the merge; `renumber` fixes the id and its citations |

A project on the original gets these formats when it moves to the
Co-op kit: `records.py migrate` converts the records once (S-050), as
a step of `coop-kit migrate` (S-078).

## Repository services: GitHub, GitLab and Gitea

Today the kit, on a remote that is not GitHub, installs "everything
except the GitHub part": no CI, no automatic review, no protection.
With several collaborators that is not enough, because the guarantee
lives in the CI. The plan adds a single layer (`scripts/forge.py`) with
one backend per service.

| What the kit uses | GitHub | GitLab | Gitea |
| --- | --- | --- | --- |
| PR, draft, labels, review request | Yes | Yes | Yes |
| Blocking a direct push to `main` | Ruleset; on a private repository it asks for a paid plan | Protected branch, on the Free plan | Branch protection |
| Required checks for the merge | Ruleset | The option "Pipelines must succeed" | "Enable status check" |
| Required approval | Ruleset | Premium only. On Free the approval exists but is optional | "Required approvals", with a list of who counts |
| Agreement per class (the kit's check) | A workflow on the review event | A job in the pipeline of the merge request. It does not run by itself when someone approves: the author's agent runs it again | A workflow on the event `pull_request_review` |
| Stopping the PR from turning off its own check | The check required by name, and a code owner on `.github/` | The CI file kept in another project, protected (all plans) | "Protected file patterns" or a code owner |
| Requiring an up-to-date branch | Yes | Yes, through the merge method | "Block merge if the pull request is outdated" |
| CI | Actions | GitLab CI, with another syntax: the three workflows are rewritten | Gitea Actions: the syntax of GitHub, with `permissions` and `concurrency` ignored; the team keeps its own runner |
| Automatic review by a model | `claude-code-action`, with the token of the Claude plan | `claude -p` in a job. The documentation cites an API key, Bedrock and Vertex, not the token of the plan | No ready integration. `claude -p` in a step, to validate |
| Page of the dashboard | GitHub Pages | GitLab Pages | None. A CI artifact or a static host of the team |
| CLI | `gh` | `glab` | `tea` covers less; the backend uses the API |
| Cloud sessions (Claude Code on the web, threads of a Claude Project) | Yes | No. Only as a local bundle, without sending the result back | No, for the same reason |

**GitLab stays.** On Premium, approval and code owner are native. On
Free, the agreement holds all the same, because the kit's check is a
job and the merge requires the green pipeline; the CI file goes to a
protected project so that a merge request cannot change it. The cost is
rewriting the CI and, by what the documentation cites, paying the
automatic review with an API key.

**Gitea stays, with reservations.** Its branch protection covers all
that the agreement needs, with no paid plan. It loses the dashboard
page, which becomes an artifact or goes to a host of the team, and it
requires its own runner. The automatic review is the doubt: if the
pilot shows that it does not run on Gitea Actions, Gitea leaves
(D-020).

**What both break** is the cloud sessions, which only clone and open a
PR on GitHub. On GitLab and Gitea the collaborators work with the
agents on their own machines. This weighs for you, who use cloud
threads like this one: if that way of working is the rule in the team,
GitHub is the only complete option.

The order of delivery is GitHub, then GitLab, then Gitea, each
validated by the same list of guarantees (S-056). What I state about
the plans of GitLab and about Gitea comes from the documentation cited
at the end, read on 2026-12-07, and not from a test. Four rows of the
table have no source in the list and come from what I know, not checked
today: the protected branch, "Pipelines must succeed" and Pages of
GitLab on the Free plan, and the lack of Pages on Gitea. They and the
automatic review on both services are the first things to check.

## Scenarios of the original kit

### Installation and life cycle

| Scenario today | With several collaborators | What changes or is lost |
| --- | --- | --- |
| New project (`install.sh new`) | Asks for the leader and the collaborators; with no answer, a team of one | Nothing is lost |
| Project under way (`install.sh existing`) | The kit comes in through the branch `coop-kit`, as the original does with `agent-kit`. The adoption PR is of the rules class | The leader approves the adoption |
| A project on the original Project Kit | `coop-kit migrate` swaps the kit and converts the records, with a team of one (S-078) | The installer refuses to put one kit over the other without the migration |
| Update (`install.sh update`, `update-from-template`) | A single PR, of the rules class. A check verifies that the files of the kit match the declared version | Two collaborators do not update the kit in parallel |
| Only the service part (`install.sh github`) | Applies the protection by the size of the team. Gains `gitlab` and `gitea` | Apply again when the team goes from one to two |
| Rules of the user (`install.sh user`) | Per person, as today, and written once when the person also has the original. Never above what the project defined | Nothing |
| The "Use this template" button | The same as a new project, with a team of one until someone is added | Nothing |
| Installation by prompt (`INSTALL-AGENT.md`) | The agent sees the team in `detect` and follows the `join` plan when the kit is already there | Nothing |
| `install.sh detect` | A new line `Team:` with the leader, who you are and whether the hooks of this agent are active | Nothing |
| Windows, in WSL | The same, per collaborator | Nothing |
| A folder without git (`--no-git`) | One collaborator only | Without a shared repository there are no several collaborators (D-022) |
| A thread of a Claude Project with no repository | One collaborator only, for the same reason | The same |
| Cloud session, Cowork, a thread with a repository | Works with GitHub: state of the team, proposals, gate, checks. The identity comes from the login | The service part and the cross review stay out, as today |
| The CLI of the service missing or not logged in | The service part is skipped, as today. The state of the team falls back to what git shows: branches and records | No list of proposals at the start of the session; the check in the CI does not change |
| GitHub Free with a private repository | The checks run and show the result, but do not hold the merge | With more than one collaborator the installer warns prominently. Options: a public repository, a paid plan, GitLab or Gitea |

### Agents and models

| Scenario today | With several collaborators | What changes or is lost |
| --- | --- | --- |
| Claude Code on the Claude plan | Everything: state of the team, proposals, gate, sessions | Nothing |
| Claude Code on another provider or a local model | Everything, as far as the model follows the skills | The CI is the guarantee when the model skips steps; the failure that repeats becomes a lesson (S-061) |
| Codex | State, gate and sessions | Nothing |
| Gemini CLI, Cursor, Copilot | State and gate, through the hooks of each | No session record, as today |
| Pi and OpenCode | State and gate, through the extension and the plugin, which come to show the team (S-051) | No session record, as today |
| An agent without hooks, and people | The rules and the CI. The `pre-push` becomes versioned and is turned on by `join` | No notice at the start of the session |
| Desktop without a terminal (project instructions) | The person proposes in text and gives the agreement on the service (S-053) | Does not write to the repository |

### Review

| Scenario today | With several collaborators | What changes or is lost |
| --- | --- | --- |
| Review before the PR, and the gate | Per collaborator, the same. The gate also becomes a check in the CI | The local hook becomes an early warning |
| Automatic review in the CI | One secret per repository | All the PRs spend from the account the team chose (D-031) |
| Cross review (`docs/review.toml`) | Turned on per project, done where the machine has both CLIs. The record says whether it ran | The review by the agent of another collaborator, from another provider, counts as a second opinion (S-052) |
| The optional `ocr` CLI | A pinned version, the same as in the CI | Nothing |
| Security review and audit | The same. The validation of a finding by an agent that did not find it can be that of another collaborator | Sensitive detail out of the TSVs |

### Dashboard, plan and knowledge

| Scenario today | With several collaborators | What changes or is lost |
| --- | --- | --- |
| Published dashboard (Pages) | One page for the team. "Your turn" per person, chosen in the browser | On Gitea, an artifact or a host of the team |
| The maker's hosted page (Artifact) | Only the leader's, at the same address | The others use the page of the team |
| Cost and sessions | Per person, added up | The team can turn it off |
| Scope ledger | The change, who proposed it, who approved | The total is no longer recorded by hand |
| Phases, backlog, closing of a phase | Closing a phase is of the plan class. A backlog row gains an owner | Nothing |
| Second Brain, lessons, code graph | The same. The graph is per session and was never versioned | A lesson that becomes a rule passes through the leader |
| Ponytail, humanizer, prototype, wizard, interview | The same. The report goes to whoever asked, in their language; the wizard separates the steps of the project and the steps of each collaborator | The level of ponytail is a decision of the project |

## The dashboard for a team

Today's dashboard answers one person: where the project stands and what
waits for them. With several collaborators it answers three more
questions: who is on what, who takes what, and what waits for each one.

| View | Today | With the team |
| --- | --- | --- |
| Today | The sentence of the project, four signs, Now, Your turn | The sentence speaks of the team. The Cost sign gives way to the Team sign. "Now in the team" has one line per person, read from the branches, the PRs and the sessions. "Your turn" belongs to whoever is looking (S-046, S-066) |
| Distribution | Does not exist | The agent's suggestion on top and, below, the items of the phase by owner, with state, dependencies and the load of each person against their capacity (S-067, D-029) |
| Scope and decisions | Map, scope ledger, decisions | Gains "Waiting for agreement", with who is missing and for how long, and "Propagation", with the branch of whoever already carries each change (S-046, S-060) |
| Cost and trust | Tokens, sessions, tests, review | Gains the pace of the team, the load per person and the findings per agent (S-069) |

The page is still one for the team, generated after each merge (S-013).
Who is looking is chosen in the browser, which remembers the choice.

### Can the dashboard act?

It can, in two levels, and without keeping a state of its own (D-026).
Everything it shows comes from the repository and from the service.
Everything it does becomes a commit, a branch or the approval of a PR.

| Way | How it acts | Does it serve? |
| --- | --- | --- |
| Published, with a sentence | The person drags the items, the dashboard builds the sentence ("Distribute the items like this: ...") and they paste it in the conversation with the agent | Yes, on every service and with every agent. It is what the dashboard already does today with "Copy sentence". It costs one paste |
| Published, with a link | The button opens the page of the PR on the service, to approve there | Yes, for the agreement. The link changes per service and comes from `forge.py` |
| Local | `dashboard.py --serve` opens the dashboard on 127.0.0.1. The action is applied through the git and the login of whoever opened it, by `forge.py` | Yes. It is the idea of `backlog browser`. There is no token on the page, and it does nothing the person could not do by hand: the agreement and the checks still hold. It does not exist in a cloud session |
| A page that calls the API of the service | The person pastes a token on the page | No. A token kept in the browser, on a public page, is the mistake an amateur does not notice. It would be three APIs |
| The native board of the service | GitHub Projects, and the boards of GitLab and Gitea | Not as the base. It asks for one issue per item, which duplicates the inventory, and they are three different products |
| A hosted page with shared data | A Claude Artifact with connectors and common state | Not as the base. It only works for whoever has a Claude account in the owner's organisation, and the purpose includes other providers. The leader's hosted page, which the kit already publishes, stays read-only |
| A coordination server | A service running with tasks and presence | No. The kit lives on the repository alone |

The local dashboard listens only on 127.0.0.1, checks a session token
on every action and refuses a request from another origin (S-068). The
three ways refused stay on record in item S-070.

### The prototype

There is a [clickable prototype](https://claude.ai/artifact/15fzaHA1ivgENULkjS8ofB)
with invented data, in the look of today's dashboard. Its texts are in
Portuguese. It stays in the branch `prototype/painel-do-time` and does
not enter `main`. It has the four views and the forms of distributing,
switched in the dark bar at the foot of the page. These three were
compared:

| Variant | Idea | In favour | Against |
| --- | --- | --- | --- |
| A, board per person | One column per person and a queue without an owner. The card is dragged | Shows the load of each one at a glance | With eight people it does not fit the screen |
| B, flow per front | One row per front and one column per state of the item. The owner is a menu on the card | Shows where the work is stuck | The load per person disappears |
| C, the agent's suggestion | The agent proposes who takes what, with the reason, and the leader accepts | It asks the least of the leader, and it is the one that works on a phone | Hides the whole |

On 2026-12-07 you chose to join two (D-029): the suggestion of C on top
and the board of A below. The prototype gained that form as variant D,
the one that opens first, and item S-067 describes it. The flow per
front does not enter the dashboard. The bar also switches the mode of
the dashboard, published or local, and the selector "Ver como" shows
what changes for someone who is not the leader.

## What already exists, and what is worth taking

On 2026-12-07 I looked for tools that coordinate several agents, or
several people with agents. None does the whole of what the kit needs.
Nearly all coordinate several agents of one person, on the same machine
and the same account. The purpose here is the opposite: several people,
each with their own account.

| Tool | What it is | What I take | What I leave |
| --- | --- | --- | --- |
| [agent-sync](https://github.com/ssheleg/agent-sync) | Claims of tasks with a deadline, in Python with no dependencies. Git's refusal of a concurrent push is the lock | The atomic claim through git and the generated, read-only board | The project is recent and small, and does not become a dependency |
| [Beads](https://github.com/gastownhall/beads) | An issue tracker for agents, with a dependency graph and the list of what is ready | The dependencies between items and the "ready item" | Its own database (Dolt) and the Go binary, which would be a second record beside the inventory |
| [ccpm](https://github.com/automazeio/ccpm) | From the requirement to the tasks, with `depends_on`, `parallel` and `conflicts_with`, synced with GitHub issues | Marking what moves in parallel and what conflicts, and the daily summary | Issues as the source of truth: it ties to GitHub and duplicates the inventory |
| [Backlog.md](https://github.com/MrLesk/Backlog.md) | Tasks in Markdown in the repository, with a local drag-and-drop web board and a static export | The dashboard in two modes: local with actions, published to read | One file per task and the Node CLI |
| [Agent teams of Claude Code](https://code.claude.com/docs/en/agent-teams) | Several Claude Code sessions under a lead, with a task list and dependencies | The measures of task size and of queue per person | It is experimental, and lives in one session and one account: it does not divide work between accounts |
| [Spec Kit](https://github.com/github/spec-kit) | From the specification to the plan and the tasks, for one agent | Nothing new: the kit already has `specify-work` and the inventory | Its page does not deal with several people |
| [ai-crew-sync](https://github.com/joaquinbejar/ai-crew-sync), [mcp_agent_mail](https://github.com/Dicklesworthstone/mcp_agent_mail), Coordigent | A server with tasks, locks, presence and messages between agents | The view "now in the team" and the summary of the team | They require a server running, and the kit lives on the repository alone |
| [vibe-kanban](https://github.com/BloopAI/vibe-kanban) | A board that starts agents on one person's machine | Nothing | The README says the project is being shut down |

None comes in as a dependency (D-027, item S-071). A collaborator can
use agent teams or subagents inside their item. That is the how, and it
does not show for the team.

## Skills: new and changed

| Skill | Situation | What it does with several collaborators | Item |
| --- | --- | --- | --- |
| `split-work` | New | Breaks the phase into parallel items, with area and dependencies | S-063 |
| `distribute-work` | New | Proposes the distribution and the redistribution; the leader accepts | S-064 |
| `claim-work` | New | Claims by the branch of fixed name; refuses an item of another owner, with an open dependency or above the limit | S-016 |
| `sync-with-main` | New | Brings `main` and solves the records by rule | S-017 |
| `handoff-work` | New | A handoff note in the PR; the next person goes on in the same branch | S-019 |
| `propose-change` | New | Opens the proposal and marks who gives the agreement | S-023 |
| `change-contract` | New | Changes a contract in three steps and warns whoever uses it | S-025 |
| `review-peer-change` | New | Reviews another person's PR | S-027 |
| `join-project` | New | Prepares a collaborator and a machine | S-029 |
| `release` | New | Compiles the fragments and marks the version | S-037 |
| `start-project` | Changed | Asks for the team and calls `split-work`, so that the inventory is born in fronts with a common base | S-004, S-063 |
| `plan-task-set` | Changed | Starts from the person's queue and checks owner, dependencies and overlap before the first change | S-018, S-020 |
| `close-task-set` | Changed | Stops recording the dashboard in the PR and points to the next ready item | S-013, S-020 |
| `record-decision` | Changed | The decision becomes a proposal when its class asks for the agreement | S-023 |
| `defer-work` | Changed | The deferred item goes back to the queue without an owner | S-062 |
| `report-to-owner`, `interview-owner` | Changed | Speak with whoever asked, in the person's language | S-028 |
| `capture-lesson` | Changed | The repeated failure of an agent becomes a lesson; a lesson that becomes a rule passes through the leader | S-061 |
| `open-code-review`, `security-review` | Changed | The review by the agent of another collaborator counts as a cross review | S-052 |
| `write-setup-wizard` | Changed | Separates the steps of the project and those of each collaborator | S-035 |
| `update-from-template` | Changed | The update of the kit is a single PR, of the rules class | S-032 |

The other skills stay as they are. The prototype still asks for the
verdict of whoever decides, who in a team is the leader.

## What to build

The 76 rows are in the [inventory](inventory/main.tsv) and the phases
in the [roadmap](roadmap.md).

| Phase | What it delivers | Items | Days |
| --- | --- | --- | --- |
| K0 Base of the kit | The source of the original imported on a branch that follows it, the name and the version, both kits on one machine, the checks of the kit in the CI, licence, README and LEIA-ME, the routine to follow the original | 7 | 7 |
| S0 Foundation | `team.toml`, `team.py`, the service layer with the GitHub backend, protection by the size of the team, review gate in the CI, conventions, the team scenario of the test suite | 10 | 7 |
| S1 Records without conflict | One file per decision, fragments, join by id, scope ledger by change, owner and dependencies in the inventory, dashboard generated after the merge, sessions per person, conversion of the records of the original | 10 | 7 |
| S2 Agreement and propagation | Change classes, the `Agreement` check, proposal before the code, `status.py` with what was agreed, notice to the affected PRs, "Your turn" per person, time for the leader to answer, the wait of the proposals measured | 11 | 8 |
| S3 Division, growth and coordination | `split-work`, `distribute-work`, capacity and absence, `join`, a collaborator joining and leaving, the account of the automatic review, claim of an item, `sync-with-main`, overlap, handoff | 13 | 10 |
| S4 Team dashboard | Today view for the team, Distribution view, local dashboard, pace of the team | 4 | 6 |
| S5 Contracts and peer review | `docs/contracts/`, change of a contract, patterns of parallel work, review of another person's PR, cross review in the team | 6 | 4 |
| S6 Services, agents and machines | GitLab and Gitea backends, parity test, Pi and OpenCode, desktop, pinned versions, personal files, migration of a project from the original, repeated failure of a check treated as a lesson | 11 | 14 |
| S7 Pilot and release | Two weeks with two or three people and different agents on a real project, the landing page in two languages, release 1.0.0 | 4 | 13 |

K0 makes the repository a kit: at its end the Co-op kit installs and
behaves like the original 1.22.0 under its own name, with the test
suite of the original passing. S0 to S2 are the minimum for two people
to work with agreement. S3 ends with a rehearsal of two people on
GitHub, before the other backends are written. The phases S0 to S7 keep
the numbers they had; K0 came in before them.

## Recommendations

1. **Proposal before the code.** It is what cuts rework the most. The
   price in days, which the scope ledger already asks for, decides when
   it is required.
2. **Start with the policy `leader`, and leave `all` as the way out.**
   The larger the team, the longer it takes to gather the agreement of
   all. The starting value asks for the leader, and for all the others
   only when the leader does not answer within `response_days`.
3. **Silence is not agreement.** The option of approving by an expired
   deadline exists in other processes and I would leave it out. A
   stalled proposal shows with its age to whoever must answer.
4. **Do not require agreement for everything new.** The classes above
   are narrow on purpose. The rest is announced and goes on.
5. **Keep `AGENTS.md` short.** The team rules go in a section of at most
   fifteen lines. The earlier version of this plan left that section out
   of a project of one person. A separate kit does not need that
   mechanism: the solo project has the original.
6. **Use the difference of agents in your favour.** If Ana uses Codex
   and you use Claude Code, the review her agent makes of your PR is
   already the cross review, with nothing to install.
7. **Every PR says who asked and which agent wrote it**, in two lines of
   the template (`Requested-by`, `Agent`), checked in the CI.
8. **Small PRs and short branches.** Agents write much code in little
   time, and a branch of one week conflicts with everything.
9. **Divide before calling people.** A new collaborator only speeds the
   project up if there is a ready item for them. `split-work` runs
   before `join`.
10. **The agreement comes before the division of the work.** You
    confirmed this order on 2026-12-07. Swapping S2 and S3 stays
    possible if the hurry becomes dividing soon: nothing in S3 depends
    on S2, and the team would work for some weeks with only the approval
    of another person on every PR (S-003).
11. **Measure the gain of dividing.** If the wait for review and for
    agreement grows more than the delivery, the remedy is a smaller item
    or less dependency between the fronts. Calling more people makes it
    worse.
12. **A notice in a chat channel stays for later.** A webhook to Discord
    or Slack at each merge would help, but it is one more service to
    configure. I would wait for the pilot to ask for it.
13. **Change the shared files of the original as little as possible.**
    Every line the two kits change in the same place is a conflict at
    each new version of the original. New behaviour goes in new files
    wherever it can.

The design patterns for the software the team builds are still those of
the first analysis and go into `docs/engineering.md` (S-026): vertical
slices per feature, ports and adapters, contract before code, a change
of interface in three steps (add, migrate, remove), an unfinished
feature behind a flag, no central register edited by hand, migrations
with an id by date.

## Where I disagreed with the request, and what entered the plan

"Make sure there is an agreement" has a cost. Each class that requires
agreement is one more queue. The plan requires it where a mistake is
expensive (scope, decision, contract, rules) and only announces the
rest.

"Everyone uses the kit" is a good premise, but using the kit is not the
same as the agent following the kit. A weak model, or an agent without
hooks, skips steps. That is why nothing that is required depends only
on the machine of whoever works.

On 2026-12-07 you accepted three adjustments that answer these two
points (D-023):

| Adjustment | What it does | Item |
| --- | --- | --- |
| Time for the leader to answer | One working day, in `team.toml`. After it the author is guided to seek the agreement of the others | S-059 |
| The wait of the proposals measured | The dashboard shows the wait per class and raises the risk "stalled proposals", with the two ways out: raise the price limit or loosen a class | S-060 |
| A repeated failure becomes a lesson | The same check failing in three PRs of the same agent or model calls `capture-lesson`, and the lesson gains a guard | S-061 |

## What is decided, and what I assumed

On 2026-12-07 you confirmed the decisions I had assumed until then:
D-011, D-012, D-017 to D-022 and D-025 to D-028. You replaced three:
the separate kit (D-030 in place of D-004), the account of the
automatic review (D-031 in place of D-009) and the language of the
repository (D-032 in place of D-010). D-030 also replaces D-001, which
named the target as a team mode of the original.

Those three had waited five days while the plan was built on them, and
redoing it cost this revision. They were choices about the goal, which
rule 3 gives to the owner, and I had filed them as assumed. The lesson
is L-001 in [lessons.md](lessons.md): a choice that shapes the target
is asked at once, with a recommendation.

These are mine and wait for your confirmation.

| Decision | What I assumed | If you prefer something else |
| --- | --- | --- |
| D-034 | The repository takes the mould of the original, the source of 1.22.0 comes in as one commit on a branch that follows the original, and the records of this project stay at the root | Merging the whole history of the original keeps the author and the reason of each line at hand, and brings 50 commits that cite pull requests of the other repository |
| D-035 | The Co-op kit installs beside the original, with the command `coop-kit` and its own folder and markers, and starts at version 0.1.0 | Another command name costs a search and replace before the release. Sharing the folder of the original would make one kit overwrite the other |

Smaller choices that are not decisions, for you to know: I read "no
Portuguese version" as being about the name, so `LEIA-ME.md` and the
other Portuguese pages of D-032 stay in the plan; the Portuguese copy
of this plan goes with the report and is not a file of the repository; the dashboard stays in Portuguese; item S-034 moved from S6
to S3, where a collaborator joins; and item S-080, the team scenario of
the test suite, is my proposal.

## Sources

Read on 2026-12-07.

- Project Kit, the original: <https://github.com/brahm/project-kit>
- GitLab, merge request approvals per plan:
  <https://docs.gitlab.com/user/project/merge_requests/approvals>
- GitLab, the CI file in another project:
  <https://docs.gitlab.com/ci/pipelines/settings>
- Claude Code on GitLab CI/CD:
  <https://code.claude.com/docs/en/gitlab-ci-cd>
- Claude Code in the cloud, platform restrictions:
  <https://code.claude.com/docs/en/claude-code-on-the-web>
- Gitea, protected branches:
  <https://docs.gitea.com/usage/access-control/protected-branches/>
- Gitea, code owners:
  <https://docs.gitea.com/next/usage/repository/code-owners/>
- Gitea Actions compared with GitHub Actions:
  <https://docs.gitea.com/1.25/usage/actions/comparison>
- Gitea Actions, supported events:
  <https://docs.gitea.com/usage/actions/faq/>
- agent-sync: <https://github.com/ssheleg/agent-sync>
- Beads: <https://github.com/gastownhall/beads>
- ccpm: <https://github.com/automazeio/ccpm>
- Backlog.md: <https://github.com/MrLesk/Backlog.md>
- Agent teams of Claude Code:
  <https://code.claude.com/docs/en/agent-teams>
- Spec Kit: <https://github.com/github/spec-kit>
- ai-crew-sync: <https://github.com/joaquinbejar/ai-crew-sync>
- mcp_agent_mail: <https://github.com/Dicklesworthstone/mcp_agent_mail>
- vibe-kanban: <https://github.com/BloopAI/vibe-kanban>

Of the coordination tools I read the presentation page and the
documentation. I installed and ran none of them. Of the original kit I
read the repository at version 1.22.0 and compared its tree with this
one.
