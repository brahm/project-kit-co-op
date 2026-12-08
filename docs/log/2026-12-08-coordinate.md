### 2026-12-08: coordinate the work of a team (S-016 to S-020, S-065, #42)

- `team.py claim` takes an item by pushing the branch `item/ID` without
  force: git refuses whoever comes second. It refuses an item of another
  owner, an open dependency, an item already claimed, a third claim (the
  limit of `docs/working-agreements.md`) and a clone with changes not
  committed, and opens a draft pull request when the service answers.
- `team.py away` and `back` keep an absence in the signal branch
  `away/HANDLE/DATE`; `suggest` leaves that person out.
- `scripts/overlap.py` and the state report: the person's next item,
  who is on what, who is away, stalled claims, the limit and up to three
  overlaps, all read from git as the last fetch saw it.
- The skills `claim-work`, `handoff-work` and `sync-with-main`;
  `close-task-set` now sends a moved `main` to `sync-with-main` and ends
  with the next item. To fit the new row of rule 2 in the template's
  `AGENTS.md`, rules 6 and 7 lost a few words.
- Decision, assumed in the spec: `sync-with-main` merges and never
  rebases, since a rebase of a shared branch needs a force push, which
  the ruleset refuses. The limit counts claims, not owners.
- B-027 and B-029 are done. Left undone: the dashboard reads the
  absences with S-066 (S4).
