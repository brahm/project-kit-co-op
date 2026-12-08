# S-015: an owner for the notes of the Second Brain

## Goal

A note can name the member who answers for it, and a change to it by
anyone else waits for that member's review, so the knowledge one person
keeps is not rewritten without them.

## Acceptance criteria

- AC-1. A note may have an `Owner: HANDLE` line under `Updated`. A note
  without one belongs to the whole team.
- AC-2. `team.py codeowners` adds `/docs/brain/NAME.md @HANDLE` to
  `.github/CODEOWNERS` for each note with an owner; with "Require review
  from Code Owners" on `main`, a change to it waits for the owner.
- AC-3. `brain.py check` fails when the owner is not a member of
  `docs/team.toml`, and, in a project with `.github/CODEOWNERS`, when
  that file has no line for the note.
- AC-4. The brain's README and `update-brain` say how to set an owner
  and that someone else's note is theirs to approve.

## Out of this item

- An owner per folder: the notes sit directly in `docs/brain` (a check
  refuses subfolders), so the owner is per note.

## How it is checked

`tools/test-kit.sh`: a note owned by someone outside the team, and an
owned note that CODEOWNERS does not name, are refused; after `team.py
codeowners --write` the note's line is there and the check passes.

## Assumptions

- The review is asked through CODEOWNERS, the service's own mechanism,
  rather than a check of the kit. Writing CODEOWNERS is a change to
  `.github/`, which waits for the leader, so giving a note an owner
  needs the leader too.

## Questions for the owner

None.
