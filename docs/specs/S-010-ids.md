# S-010: the ids of the records across branches

## Goal

Two people who add a decision, a backlog row, a lesson or an item at the
same time no longer take the same number without knowing it. The next
free id looks at the open pull requests, a clash is found before the
merge, and the fix renames one row and its citations in one command.

## Acceptance criteria

- AC-1. `scripts/ids.py next PREFIX` prints the id one above the highest
  of that prefix in the working tree, `origin/main` and every branch
  pushed to `origin`, with at least three digits. `--fetch` runs
  `git fetch origin` first. The prefixes are `D` (`docs/decisions.md`,
  and the files of `docs/decisions/` once S-009 makes them), `B`
  (`docs/backlog/deferred.tsv`), `L` (`docs/lessons.md`), and any other
  prefix is the inventory's (`docs/inventory/*.tsv`).
- AC-2. `scripts/ids.py check` lists each id this branch added since it
  left `main` that `main` or another pushed branch also added since
  then, with the branch and the `renumber` command to run, and exits 1;
  otherwise it says none and exits 0.
- AC-3. `scripts/ids.py renumber OLD NEW` writes NEW for OLD in every
  tracked file of `docs/`, `HISTORY.md` and `changes/`, and renames a
  file whose name holds OLD. It refuses, changing nothing, when NEW is
  taken anywhere, when OLD is not in its register, or when OLD is there
  twice (main was already taken in, so the citations of the two rows
  cannot be told apart).
- AC-4. The skills that add a row take the id from `ids.py next`
  (`record-decision`, `defer-work`, `capture-lesson`, `plan-task-set`),
  and `close-task-set` runs `ids.py check` before taking `main`.

## Out of this item

- A check of the clash in the CI: the CI already refuses an id used
  twice on the result of the merge (`check-docs.py`), which is where it
  matters; a clash with another open pull request is the business of
  whichever merges second.
- The ids of the security register, which `security.py record` gives.

## How it is checked

The team scenario of `tools/test-kit.sh`: Ana pushes a branch with a new
decision; Bia's `next` gives the number after it; Bia's own row with
Ana's number makes `check` fail naming Ana's branch; `renumber` moves
Bia's row and a citation in HISTORY.md, and `check` passes.

## Assumptions

None.

## Questions for the owner

None.
