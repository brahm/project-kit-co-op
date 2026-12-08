# S-062: who does each item, and what it waits for

## Goal

The distribution of the work is a record of the project (D-025): each
row of the inventory says who does it and which items it needs done
first, so the team and its agents read the queue from the inventory.

## Acceptance criteria

- AC-1. The inventory has the columns `owner` (a handle of
  `docs/team.toml`, or `-` while the item waits in the queue) and
  `depends` (ids of the inventory separated by commas, or `-`), after
  `phase`. The template's example rows and its README have them.
- AC-2. `check-records.py` refuses an owner outside the team, a
  dependency on an item that does not exist, and a circle of
  dependencies (an item on itself included), naming the circle. It
  checks this on every run, with or without a base branch.
- AC-3. `plan-task-set` reads `depends` before the work and sets the
  `owner` to the handle `team.py who` names; `defer-work` sets the owner
  of an item that moves whole back to `-`.

## Out of this item

- Claiming an item, the suggestion of the next ready item and
  redistribution by the leader: phase S3.
- Converting the inventory of an existing project (S-050).

## How it is checked

`tools/test-kit.sh`: an owner outside the team and two items that depend
on each other are refused by `check-records.py`; every other scenario
runs with the new columns.

## Assumptions

- "A deferred item goes back to the queue without an owner" is a step
  of `defer-work`, with no check: a partly deferred item keeps its owner.

## Questions for the owner

None.
