# S-013: the dashboard recorded by the CI after the merge

## Goal

Two pull requests open at once no longer both rewrite the history of the
dashboard. The history is recorded once per merge, by the CI, on a
branch that no person writes, so a work branch touches only the sources
it changed.

## Acceptance criteria

- AC-1. On every push to `main`, the job `record` of `checks.yml` runs
  `dashboard.py --record` and commits `history.tsv`, `snapshot.tsv` and
  `changes.tsv` to the branch `kit-data` (at its root), on top of its
  last commit, with git's plumbing; it pushes nothing when they did not
  change, and creates the branch on its first run.
- AC-2. `dashboard.py` reads the three files from `docs/dashboard/` when
  they are there, and otherwise from `origin/kit-data`; without either,
  as empty. The Pages workflow fetches `kit-data` before it builds.
- AC-3. `check-records.py` no longer fails on changes of status not
  recorded, and `status.py` no longer reports them. Rule 20 of the
  template's `AGENTS.md`, `close-task-set`, `start-project`, the pull
  request form and the dashboard's page say that the CI records it.
- AC-4. The template no longer has the three files. The first `--scope`
  of a project whose ledger is empty writes where the scope starts,
  which the first `--record` of `start-project` used to write.

## Out of this item

- Moving this repository's own history to `kit-data`: it is done with
  the rest of its records when S1 closes (S-050).
- The scope ledger by change (S-043), which still lives on `main`.

## How it is checked

`tools/test-kit.sh`: the project under way records with the same steps
as the job (the push replaced by a local ref), leaving the work tree
clean and the history on `kit-data`; a change of status passes
`check-records.py` without a record; the scope ledger starts from the
first `--scope`; two branches that add items join without any record.

## Assumptions

- The branch is `kit-data`, written only by the CI with the workflow's
  token, and not under a ruleset (D-047, assumed).

## Questions for the owner

None.
