# S-012: the record TSVs joined row by row, and an owner for each backlog row

## Goal

When a branch takes `main`, the rows of the record TSVs join by their id
instead of line by line. `merge=union` kept both lines of a row that
both branches changed, and brought back a row one side had deleted.
Each row of the backlog also names who will do it.

## Acceptance criteria

- AC-1. `scripts/records.py merge BASE OURS THEIRS` joins three versions
  of a TSV by its first column, or by the whole line when the first
  column is `date` (a ledger). A change on one side is taken, the same
  change on both is taken once, a deletion on one side holds when the
  other did not change the row, and two different changes of a row are
  a conflict between git's markers (exit 1). The rows of ours keep their
  order and the new rows of theirs follow. When the headers differ or a
  key repeats, `git merge-file` does the merge.
- AC-2. The template's `.gitattributes` marks the record TSVs
  `merge=records`; the Markdown records stay `merge=union`.
- AC-3. `records.py install` copies the script into the git directory
  and sets `merge.records.driver` to run that copy. `status.py` runs it
  at every start, silently, and never fails on it.
- AC-4. `docs/backlog/deferred.tsv` has an `owner` column after
  `to_phase`: a handle of `docs/team.toml` or `-`. `check-backlog.py`
  refuses another value. `defer-work` and the backlog's README say so.

## Out of this item

- The owner and the dependencies of the inventory rows (S-062).
- Converting the backlog of an existing project to the new column
  (S-050, `records.py migrate`).
- A merge made on GitHub's server, which runs no driver: the fragments
  (S-011) and `ids.py` keep those from conflicting.

## How it is checked

`tools/test-kit.sh`: a clone's first `status.py` sets the driver; a row
both branches changed alike comes out once; an id two branches both took
with different rows is a conflict naming the row; joined without the
driver, `dashboard.py --check` still names the id used twice; an owner
outside the team is refused.

## Assumptions

- The driver runs a copy kept in the git directory, refreshed by each
  `status.py`, so that merging a branch cannot run that branch's version
  of the driver during the merge.
- `owner` sits after `to_phase`, the column that says when the row comes
  back.

## Questions for the owner

None.
