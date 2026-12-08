# S-014: sessions recorded per person

## Goal

Each member's sessions are recorded in a file of their own, so two
people's pull requests never change the same file, and the dashboard
adds them up. The team can turn the record off (D-021).

## Acceptance criteria

- AC-1. `sessions.py record` writes the row of a session to
  `docs/dashboard/sessions/HANDLE.tsv`, the handle of the member of
  `docs/team.toml` who works in it: the only member of a team of one,
  otherwise the one `team.py who` names, otherwise `unknown`.
- AC-2. `record_sessions = false` in `docs/team.toml` makes it record
  nothing; `team.py check` refuses a value that is not true or false.
- AC-3. The dashboard reads every file of the folder and the single
  `sessions.tsv` of a project made before this version.
- AC-4. The template has the folder with a README, no `sessions.tsv`,
  and `.gitattributes` joins the files of the folder by row.

## Out of this item

- Per-person views on the dashboard (who spent what): the files keep
  it, the page adds them up. A later phase can show it.
- Moving this repository's `sessions.tsv` (S-050 and the close of S1).

## How it is checked

`tools/test-kit.sh`: a team of one records to the leader's file; with
the record turned off nothing is written; in a team of two, a session of
`bia` goes to `bia.tsv`; the dashboard builds from the folder.

## Assumptions

- A team of one does not ask the service who is working, so no network
  call is made at every turn; a team of two or more asks once a turn.

## Questions for the owner

None.
