# Decision log

One row per decision, newest first. A decision is never erased: when
another replaces it, its status becomes "Replaced by D-nnn" and it moves to
the second table. The owner of the project takes the decisions; the date is
the day they were taken. The reason and the consequences of each one are
in the [project log](project-log.md#decisions-with-their-reasons-and-consequences).

Agents and contributors do not take the owner's decisions: the goal, the
scope, and anything that conflicts with a row of this page. When a task
conflicts with a current decision, they stop and ask the owner. What the
owner left unspecified and the work needs, an agent settles so that the
work keeps moving, and records here with its reason and the status
"Current (assumed, not contested)" until the owner confirms it or replaces
it. Rule 3 of [AGENTS.md](../AGENTS.md) draws the line.

## Current

| Id | Date | Decision | Status |
| --- | --- | --- | --- |
| D-047 | 2026-12-08 | The dashboard history that the CI records after each merge (`history.tsv`, `snapshot.tsv`, `changes.tsv`) lives on a branch named `kit-data`, at its root, written only by the `record` job of `checks.yml` with the workflow's token; no ruleset guards it, since a person who can push there can already change the workflow | Current (assumed, not contested) |
| D-046 | 2026-12-08 | `docs/team.toml` holds no contact information of a person: a member is a handle, a language and a time zone, `team.py check` refuses any other field, and the collaborator of a session is known by `COOP_KIT_MEMBER` or the login of the service's CLI | Current |
| D-045 | 2026-12-08 | The name of a branch is free inside lower case letters, digits, `.`, `_`, `-` and `/`, and not `main`; a prefix per person or per item is the team's choice, not a check | Current |
| D-044 | 2026-12-08 | The local hooks keep refusing a pull request whose code has no review recorded; the required check in the CI is the guarantee (D-012), and the refusal stays because, in Claude Code, a hook that lets the command through shows the agent nothing | Current |
| D-043 | 2026-12-07 | The rules and the skills keep the word "owner": one sentence of the template's `AGENTS.md` and of the user-level rules says that the owner is the leader of `docs/team.toml` and that a report goes to whoever asked, instead of replacing the word in every page | Current |
| D-041 | 2026-12-07 | Before 1.0.0 the version of the Co-op kit moves one minor step per phase: a phase's changes go under the next minor version in HISTORY.md, unreleased, which docs/kit.md of the template takes at the phase's first change, and the version gets its date when the phase closes; K0 closes as 0.1.0, S0 builds 0.2.0, and 1.0.0 is the release after the pilot | Current |
| D-040 | 2026-12-07 | Project Kit Co-op is a fork of the original Project Kit at 1.23.1: its files are its own from then on, in the mould of the original and with the records of this project at the root, no new version of the original is taken, and nothing goes back to it as a routine; the branch upstream/project-kit stays as the record of what was imported | Current |
| D-039 | 2026-12-08 | When both kits are on one machine, the rules and skills of the user are the original's: the Co-op kit takes its own rules out of a file that has the original's, does not add its skills there, and counts the defaults of either kit | Current |
| D-038 | 2026-12-07 | The plan is approved for development: the approved state is the first commit of main in brahm/project-kit-co-op, with no earlier history, and phase K0 starts | Current |
| D-037 | 2026-12-07 | The kit is under the MIT licence, the same as the original Project Kit | Current |
| D-035 | 2026-12-07 | The Co-op kit installs beside the original on the same machine, with its own command (`coop-kit`), home folder, variables and markers, and has its own version: 0.1.0 at the start and 1.0.0 at the release after the pilot; `docs/kit.md` says which version of the original it stands on | Current |
| D-033 | 2026-12-07 | The project is named Project Kit Co-op, with no Portuguese version of the name, and lives in a new repository, brahm/project-kit-co-op, which starts with no history of versions or pull requests | Current |
| D-032 | 2026-12-07 | This repository is in en-US with a Portuguese version, in the same mould as the original Project Kit | Current |
| D-031 | 2026-12-07 | Who pays the automatic review is defined by the team: with one developer it is their account; when more developers join, the team decides whose account is used | Current |
| D-030 | 2026-12-07 | The target is Project Kit Co-op, a kit separate from the original Project Kit, for several people, machines and coding agents on the same repository, because team support inside the original would add a complexity that solo developers do not need; done means the `In` rows of docs/inventory/main.tsv built and validated in a pilot | Current |
| D-029 | 2026-12-07 | On the team dashboard, the Distribution view joins the agent's suggestion, on top, and the board per person, below; the choice was made on the prototype of the branch prototype/painel-do-time | Current |
| D-028 | 2026-12-07 | Each collaborator uses their own account and the kit reads no quota and no invoice of any provider: capacity is declared in days per week in docs/team.toml, a spent quota is a notice from the collaborator, consumption per person appears only as load, and quality is counted per agent, never as a ranking of people | Current |
| D-027 | 2026-12-07 | No outside coordination tool becomes a dependency of the kit; ideas from agent-sync, Beads, ccpm and Backlog.md come in: the atomic claim through git, dependencies and the ready item, the local board and the summary of the team | Current |
| D-026 | 2026-12-07 | The dashboard keeps no state of its own and acts in two levels: published, where the action becomes a sentence for the agent and a link to the service, and local (`dashboard.py --serve`, only on 127.0.0.1), where the action is applied through the git and the login of whoever opened it; a service token in the browser, the service's native board and a coordination server stay out | Current |
| D-025 | 2026-12-07 | The distribution of the work is a record of the project: the inventory gains the columns `owner` (who does the item) and `depends` (which item it depends on); the leader distributes and redistributes, and each collaborator takes a ready item that has no owner; what is in progress stays in the branch and the PR (D-011) | Current |
| D-024 | 2026-12-07 | The purpose: the kit empowers amateurs and solo programmers in building software; the version for squads, now Project Kit Co-op, coordinates a large project so that several collaborators divide the work, each on their own Pro or Max account or that of whichever provider they use, and reach a result faster | Current |
| D-023 | 2026-12-07 | Three adjustments to the agreement enter the plan: a time for the leader to answer, the wait of the proposals measured with a trigger to loosen the policy, and the repeated failure of a check by one agent or model treated as a lesson | Current |
| D-022 | 2026-12-07 | Working with several collaborators requires git and a shared remote; a folder without git or the files of a Claude Project stay with one collaborator | Current |
| D-021 | 2026-12-07 | Sessions are recorded per person in docs/dashboard/sessions/ and added up on the dashboard; the team can turn the record off | Current |
| D-020 | 2026-12-07 | GitLab and Gitea stay as options, delivered after GitHub, each with the guarantee the service offers; cloud sessions exist only with GitHub; Gitea leaves if the automatic review does not run in its CI | Current |
| D-019 | 2026-12-07 | Rule 3 keeps three levels with several collaborators: what needs agreement, what the agent assumes and the approval of the PR confirms, and the how | Current |
| D-018 | 2026-12-07 | The agreement is the approval of the pull request, verified by a check in the CI against the policy of docs/team.toml read from the base branch; main only holds what was agreed, and a proposal is an open PR | Current |
| D-017 | 2026-12-07 | The kit serves teams of 1 to 8 collaborators and behaves by the size of the team in docs/team.toml, with no mode to turn on: with one it acts as today's kit, from two on the agreement applies; the records have the same format in both cases | Current |
| D-016 | 2026-12-07 | GitHub, GitLab and Gitea are the repository services considered; whatever breaks much of what exists on GitHub is dropped | Current |
| D-015 | 2026-12-07 | A project can start with one collaborator and receive others over time, or start with several | Current |
| D-014 | 2026-12-07 | All collaborators use the kit and have the same controls of the project | Current |
| D-013 | 2026-12-07 | A change of scope, or something new or different, is propagated to the other collaborators and only holds with the agreement of the leader or of the others | Current |
| D-012 | 2026-12-02 | The guarantee stays in the CI and in the rules of the repository service; local hooks only warn | Current |
| D-011 | 2026-12-02 | Who is doing what right now stays in the branches and the PRs, not in files of the repository | Current |
| D-003 | 2026-12-02 | What has no meaning for a team of one person is marked N/A for it, and the reverse | Current |
| D-002 | 2026-12-02 | Out-of-scope items keep their row and their reason in the inventory | Current |

## Replaced

| Id | Date | Decision | Status |
| --- | --- | --- | --- |
| D-042 | 2026-12-07 | A member of `docs/team.toml` may give an `email`, git's `user.email`, as the third way to know who the collaborator of a session is, after `COOP_KIT_MEMBER` and the login of the service's CLI | Replaced by D-046 |
| D-034 | 2026-12-07 | The repository becomes the source of the kit in the mould of the original (`project-template`, `install.sh`, `user-level`, `desktop`, `tools`, `site`, `assets`), imported from Project Kit 1.22.0 as one commit on a branch that follows the original, one commit per version, so that each new version arrives by merge and the history of commits and pull requests of the original stays out; the records of this project and the installed kit that runs it stay at the root | Replaced by D-040 |
| D-036 | 2026-12-07 | No pull request and no version is opened until the owner approves the plan for development | Replaced by D-038 |
| D-010 | 2026-12-02 | The repository of this project is in pt-BR; whatever is taken to brahm/project-kit is translated to English | Replaced by D-032 |
| D-009 | 2026-12-02 | The automatic review of the team mode is paid by an API key of the organisation, not by a member's personal plan | Replaced by D-031 |
| D-008 | 2026-12-02 | Session metrics stay out of the repository; publishing them added up per person is opt-in | Replaced by D-021 |
| D-007 | 2026-12-02 | The team mode requires an organisation with GitHub Team or a public repository, because it needs rulesets | Replaced by D-020 |
| D-006 | 2026-12-02 | One product decider and owners per technical area, recorded in docs/team.md | Replaced by D-013 |
| D-005 | 2026-12-02 | The team mode is designed for squads of 2 to 8 people | Replaced by D-017 |
| D-004 | 2026-12-02 | The squad version is a team mode of the same Project Kit, not a separate kit; the solo mode is a team of one person | Replaced by D-030 |
| D-001 | 2026-12-02 | The target is the team mode of Project Kit: several people, machines and coding agents on the same repository, with the inventory of docs/squad-kit.md built and validated in a pilot | Replaced by D-030 |
