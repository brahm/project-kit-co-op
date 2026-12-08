### 2026-12-08: split and distribute the work (S-021, S-063, S-064, #41)

- The skills `split-work` and `distribute-work`, called by
  `start-project` and `close-phase` in a team, and `team.py suggest`:
  one owner per area, the areas others depend on first, by the open work
  per day of capacity. Only the leader distributes; the owners go in a
  pull request.
- The `Agreement` check classes as `plan` a change of an owner that was
  set, or taking it away; taking an item without an owner is the claim
  and needs no class, so `plan-task-set` setting one's own owner waits
  for nobody.
- `docs/working-agreements.md` in the template, of the `rules` class:
  the size of a pull request, the time to review and 2 items in progress
  per person, which `claim-work` will read.
- The template's `AGENTS.md` lost three sentences that repeated others,
  to make room for the skills of the team in rule 2 within its limit.
