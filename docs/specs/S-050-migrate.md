# S-050: converting the records of an older kit

## Goal

A project made with the original Project Kit (1.22.0 or newer), or with
an earlier version of this one, takes the record formats of phase S1
with one command, run once, without losing a row or a reason.

## Acceptance criteria

- AC-1. `python3 scripts/records.py migrate` adds, filled with `-`, the
  columns `owner` and `depends` of the inventory, `owner` of the backlog,
  and `change` and `branch` of the scope ledger, where they are missing.
- AC-2. When `docs/decisions/` has no page, it writes one per row of
  `docs/decisions.md` (both tables), with the row's date and status and
  the section of the project log "Decisions, with their reasons and
  consequences" that names it ("D-004 to D-007" names four); a page
  whose section is shared starts with its own row's sentence. It removes
  from the log the subsections it moved, keeps one that names no
  decision, and writes the index.
- AC-3. It moves `docs/dashboard/sessions.tsv` to the leader's file in
  `docs/dashboard/sessions/`.
- AC-4. When neither `kit-data` nor `origin/kit-data` exists, it commits
  `history.tsv`, `snapshot.tsv` and `changes.tsv` to a local branch
  `kit-data` and removes them from `docs/dashboard/`; the dashboard reads
  the local branch until it is pushed.
- AC-5. Each step runs only when it is still to do; a second run says
  there is nothing to convert. `update-from-template` runs it.

## Out of this item

- The text of a page above "## Current" of `docs/decisions.md`, which
  `update-from-template` brings with the template's other pages.
- HISTORY and the project log keep their content; only new entries are
  fragments (S-011).

## How it is checked

`tools/test-kit.sh`: a project put back in the older formats is
converted; the pages hold the decision and its reason, the log loses the
section, the sessions and the history moved, the checks of the backlog,
the decisions and the dashboard pass, and a second run converts nothing.
The conversion of this repository at the close of S1 is the check on
real records.

## Assumptions

- A decision with no section in the log gets a title from the first
  words of its row.

## Questions for the owner

None.
