# S-009: one page per decision

## Goal

Two people who record a decision at the same time never edit the same
lines. Each decision is a page of its own, with who proposed it and its
pull request, and `docs/decisions.md`, which the agents, the dashboard
and the automatic review read, becomes an index written from the pages.

## Acceptance criteria

- AC-1. A decision is `docs/decisions/D-nnn.md`: a title `# D-nnn:
  words`; a table of one row with its date, its status, who proposed it
  and its pull request (`-` until they are known); then the paragraphs
  **Decision**, **Why**, **What followed** and **Consequences**. The
  template has D-001 to D-003 as examples.
- AC-2. `scripts/decisions.py index` writes the two tables of
  `docs/decisions.md` (Current, then Replaced), newest first, one row
  per page with its id, date, the **Decision** paragraph on one line and
  its status. What the page says above `## Current` is kept.
- AC-3. `scripts/decisions.py index --check`, run by `check-all.sh` and
  the CI, fails while the tables differ from what the pages give, and
  names the command that fixes it. A page without its row or its
  **Decision** paragraph stops both, naming the page.
- AC-4. Without `docs/decisions/`, a project from before this change,
  `index` refuses to write and `--check` passes: the table stays the
  log until the records are converted (S-050).
- AC-5. `record-decision` and `start-project` write pages and run
  `index`; the reasons of a decision live in its page, so the template's
  project log loses its section of decisions and keeps "What changed
  direction". `ids.py renumber` renames the page with its id.

## Out of this item

- Moving the decisions of this repository to pages: S-050 converts a
  project's records, and this one is converted with it when S1 closes.
- Writing the index after the merge on the CI: S-013 decides what the CI
  generates; `docs/decisions.md` joins by union (`.gitattributes`) and
  `index` puts it right on the branch.

## How it is checked

`tools/test-kit.sh`: a status changed in a page makes `index --check`
fail until `index` runs, and `check-docs.py` then refuses the unknown
status; an assumed status in a page reaches `status.py`; in the team
scenario, decisions are pages, and `renumber` renames Bia's page.

## Assumptions

None.

## Questions for the owner

None.
