# S-021, S-063 and S-064: split and distribute the work

## Goal

In a team, a phase comes in items that several people can do at once,
and each item gets an owner by a proposal the leader decides (D-025,
D-028). The design is in [the plan](../plan.md#how-the-work-is-divided-and-distributed).

## Acceptance criteria

- AC-1. `split-work` breaks a phase into items that fit one session and
  one pull request, with `area` and `depends`, the common base first,
  proposed in a pull request before any code. `start-project` and
  `close-phase` run it in a team (S-063).
- AC-2. `team.py suggest [--phase P]` proposes, for the open items of the
  phase without an owner, one owner per area, the areas that others
  depend on first, by the open work per day of `days_per_week` (5 by
  default). `--write` writes the column `owner`. `team.ready` lists the
  open items whose dependencies are done and that have no owner or
  belong to a person (S-064).
- AC-3. `distribute-work` shows the proposal to the leader, who decides;
  the owners go in a pull request. A change of an owner that was set, or
  taking it away, is the `plan` class; taking an item without an owner
  is a claim and needs no class (S-064).
- AC-4. `docs/working-agreements.md` gives the size of a pull request,
  the time to review and the items in progress per person, and a change
  to it is the `rules` class (S-021).

## Assumptions

- An item counts as one unit of work: the inventory has no size per item.
- The suggestion ignores who is away until `team.py away` exists
  (S-065, the coordination pull request of S3).
