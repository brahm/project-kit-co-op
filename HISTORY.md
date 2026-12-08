# Project Kit Co-op history

A short record of what is being done in Project Kit Co-op, newest first, for
anyone visiting the repository. Each line is one change; the reasons and the
details are in the [project log](docs/project-log.md), the
[decisions](docs/decisions.md) and the pull requests, and the current state
is on the [progress dashboard](docs/dashboard/README.md).

How to write a line: one change, one sentence or two, in plain words for a
visitor, prefixed `Added:`, `Changed:`, `Fixed:` or `Removed:`, with the
pull request numbers at the end. When a release is made, the "since"
heading becomes "Changes in VERSION (DATE)" and a new "since" heading goes
on top.

## Changes since 0.0.0 (unreleased)

* Changed: The project became Project Kit Co-op, a kit of its own made
  from Project Kit 1.22.0 and no longer a team mode of the original. The
  plan (docs/plan.md) gained the base of the kit, both kits on one
  machine, the routine to follow the original and the migration of a
  project from the original. The inventory went from 65 to 76 items, in
  nine phases.
* Changed: The repository is now in English, with `LEIA-ME.md` as the
  Portuguese version of the README. The plan, the inventory, the
  decisions and the log were translated.
* Changed: The plan was read again by the purpose of the version for
  teams, dividing a large project among several collaborators, each on
  their own account. The division and the distribution of the work, the
  capacity of each collaborator and the team dashboard came in; the form
  of the dashboard was chosen on a clickable prototype in the branch
  `prototype/painel-do-time`. The inventory went from 57 to 65 items, in
  eight phases.
* Changed: The plan was redone on version 1.22.0: the team starts with
  one collaborator and grows, a change of scope is propagated and needs
  the agreement of the leader or of the others, and GitLab and Gitea
  come in as repository services beside GitHub. The inventory went from
  37 to 57 items, in seven phases.
* Changed: The installed kit was updated from version 1.17.0 to 1.22.0:
  new dashboard, record of changes of scope, optional code graph,
  optional cross review and extensions for Pi and OpenCode.
* Fixed: The text of the MIT licence, used by the skills from outside,
  was missing in `LICENSES/` and the REUSE check of the CI failed.

* Added: Project Kit 1.17.0, with the rules, the skeleton of the
  documentation, the backlog register and the progress dashboard.
* Added: The analysis of what changes for teams, the inventory and the
  roadmap in six phases.
