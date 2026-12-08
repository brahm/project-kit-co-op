# Goals of Project Kit Co-op

*Set on 2026-12-02, revised on 2026-12-07. Each rule points to its entry in
[decisions.md](decisions.md).*

Project Kit Co-op is the Project Kit for a team: several people, machines and coding agents working on the same repository.

## The purpose

In Brahm's words, on 2026-12-07 (D-024): the purpose of the kit is to
empower amateurs and solo programmers in building software. The purpose
of the version for teams is to coordinate a large project so that
several collaborators divide the work, each on their own Pro or Max
account, or that of whichever provider they use, and reach a result
faster. An item of the plan is justified when it helps to divide the
work, or when it stops the division from breaking the project.

## The target

A kit of its own, made from Project Kit 1.22.0 and separate from it
(D-030): installed once in a repository and used by 1 to 8
collaborators (D-017) who join over time or start together (D-015), on
different machines, each with the coding agent they prefer, on GitHub,
GitLab or Gitea (D-016). A change of scope is propagated to all and
only holds with the agreement of the leader or of the others (D-013).
The kit divides each phase into items that move at the same time and
distributes them among the collaborators (D-025), and the dashboard
shows the team and acts for it (D-026). The records do not conflict at
the merge and the guarantee stays in the CI (D-012). Done means every `In` row of
[inventory/main.tsv](inventory/main.tsv) built, and the pilot of phase
S7 concluded with no friction that did not become a lesson. The plan is
in [plan.md](plan.md).

## The rules of the target

1. **In scope:** what counts, and which reference sets the behaviour (D-030).
2. **Out of scope but kept on record:** what is not built, with the reason.
   Such rows stay in the inventory with their mark and reason, and the
   architecture must not rule them out (D-002).
3. **Not applicable:** what has no meaning on this platform, unless the
   platform has an equivalent (D-003).
4. **A new version of the reference** is a review of the inventory, not a
   change of target in the middle of a phase.

## Verification

What the work is checked against, and where: see
[verification.md](verification.md).

## Technology and distribution

The same as Project Kit: bash, Python 3.11 or newer, `gh`, GitHub
Actions and the configuration files of each agent. The kit is
distributed by its own `install.sh`, from its own repository,
brahm/project-kit-co-op (D-033), with one backend per repository
service (D-016), and installs beside the original on the same machine
(D-035).

## Documentation and code

The project is documented for outside contributors, human or agent:
architecture, decisions, roadmap and diagrams. Every source file is
commented so that a person or an agent understands how it works by
reading it alone ([CONTRIBUTING.md](../CONTRIBUTING.md#comments)).

## What is not done

Whatever a set of tasks leaves undone is recorded with its reason in
[backlog](backlog/README.md), and the backlog of a phase is worked at the
end of that phase.
