# S-037: the release skill

## Goal

A project made from the template releases a version the same way every
time: its history folded under the version, agreed like any rule, and a
tag that says who released it and who asked.

## Acceptance criteria

- AC-1. The skill `release` of the template starts only on the owner's
  yes for a named version, and proposes that version from the kinds of
  the waiting lines (`Removed:` or breaking, `Added:`, the rest).
- AC-2. It folds `changes/` and any "(unreleased)" section with
  `fragments.py history VERSION --date`, and stops on its refusals.
- AC-3. The release is one pull request alone, of the rules class in a
  team (`propose-change`).
- AC-4. After the merge it tags the merged commit with an annotated tag
  `vX.Y.Z` whose message names who released and who asked, and pushes
  it; a tag is never moved, a fix is a new version.
- AC-5. Rule 3 of `AGENTS.md` names the skill beside the release, which
  is the owner's call, and every copy of the
  rules and the skill lists (README, LEIA-ME, the chat apps' text) has
  it; `tools/build-kit.py` makes its zip.

## Left out

- A release page on the service, made only when the owner asks; no
  `forge.py` operation for it.
- The release of the Co-op kit itself (S-081), which follows this skill
  after the pilot.
