# S-011: the HISTORY lines and the log entry as fragments

## Goal

Two pull requests open at once no longer change the same lines of
`HISTORY.md` and of the project log. Each set of tasks writes its own
files, so GitHub's merge button, which does not read `.gitattributes`,
never shows a conflict on them.

## Acceptance criteria

- AC-1. A set of tasks writes its HISTORY lines in `changes/NAME.md`
  and its log entry in `docs/log/NAME.md`, `NAME` being the date and the
  branch. Rules 21 and 22 of the template's `AGENTS.md`, `close-task-set`,
  the pull request form, `HISTORY.md`, the project log and the two
  folders' READMEs say so.
- AC-2. `check-records.py` takes a new or changed fragment in place of
  its record, and still fails when a change has neither.
- AC-3. `scripts/fragments.py check` refuses a HISTORY fragment whose
  lines do not start with `* Added:`, `* Changed:`, `* Fixed:` or
  `* Removed:` (or go on indented), and a log fragment that does not
  start with `### YYYY-MM-DD: title`. It runs in `check-all.sh` and the
  CI.
- AC-4. `fragments.py history VERSION` writes "Changes in VERSION (DATE)"
  above the first section of `HISTORY.md`, newest fragment first, takes in
  the lines of a first section headed "(unreleased)", deletes the
  fragments, and refuses a version already there or a release with
  nothing in it.
- AC-5. `fragments.py log` puts the log fragments at the top of the
  timeline, newest first, and deletes them; `close-phase` runs it.
- AC-6. The fragments are searched by `brain.py find`, their ids checked
  by `check-docs.py`, renumbered by `ids.py`, and left out of the review
  fingerprint like the records.

## Out of this item

- Moving this repository's own HISTORY and log to fragments: done with
  the rest of its records when S1 closes (S-050).

## How it is checked

`tools/test-kit.sh`: a change with only fragments passes
`check-records.py`; a fragment without its prefix and a release with
nothing in it are refused; both folds leave the fragments deleted, the
release as the first section with the older unreleased lines, and the
entry at the top of the timeline; two people's branches with fragments
merge without a conflict and pass the checks.

## Assumptions

- A fragment is named `YYYY-MM-DD-BRANCH.md`, the slashes as dashes, so
  the name orders them and two branches never pick the same one.
- The log is folded when a phase closes, the HISTORY at a release. Until
  then the newest entries are read in the folders.

## Questions for the owner

None.
