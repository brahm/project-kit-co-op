# S-043: the scope ledger names the items of each change

## Goal

Each row of `scope.tsv` says which items entered or left the scope, on
which branch, so the change of a pull request can be compared with the
change of its inventory. The count alone let a swap of one item for
another pass, and did not say which items a row was about.

## Acceptance criteria

- AC-1. `scope.tsv` has the columns `change` (`+ID` for an item that
  entered, `-ID` for one that left, separated by spaces, or `-`) and
  `branch` (the branch the row was written on, or `-`). A ledger without
  them is read with `-` in both, and rewritten with them by `--record`.
- AC-2. `dashboard.py --scope` fills `change` with the items that
  entered or left the scope since the merge base with `origin`'s default
  branch and that no row added since then names; without a base, `-`.
- AC-3. `check-records.py` fails while an item entered or left the scope
  since its base and no row of `scope.tsv` added since then names it,
  and says to run `--scope`.
- AC-4. The totals stay worked out from the `items` column, so two
  pull requests that both change the scope still add up once merged.

## Out of this item

- Showing the ids on the dashboard's page: the sentence of each row
  says what changed.
- Converting the ledger of an existing project (S-050), which `--record`
  already does.

## How it is checked

`tools/test-kit.sh`: a late addition records `+F-008`; a swap of an
item for another keeps the count, passes `dashboard.py --check` and is
refused by `check-records.py` naming both ids.

## Assumptions

- The row keeps its branch, not its pull request: the number does not
  exist yet when the row is written, and the branch leads to it.
- "Who proposed it" is the existing `by` column (maker or agent).

## Questions for the owner

None.
