# S-003: the protection of `main` by the size of the team

## Goal

With one collaborator, `main` is protected as the original kit protects
it. From two on, no change reaches `main` without the approval of
another person, on a branch up to date with it, and nobody bypasses
that (D-017).

## Acceptance criteria

- AC-1. `setup-github.sh` reads the size of the team from
  `docs/team.toml` (`team.py size`) each time it runs.
- AC-2. With one member, the ruleset is the one of 0.1.0: no approval
  count, a code owner's review for the files of CODEOWNERS, the admins
  allowed to merge through the pull request, and checks that need not
  be up to date.
- AC-3. With two members or more: one approval, the required checks run
  on a branch up to date with `main`, and no bypass. The code owner's
  review is not required, since the leader, the one code owner, could
  never approve their own change; the approval of another person guards
  those files instead.
- AC-4. When the team cannot be read, no ruleset is written, and the
  script says why. It never falls back to the weaker protection.
- AC-5. The message says which protection was written: the checks, and
  for a team the approval with the number of members.

## Out of this item

- Running the script again when someone joins or leaves:
  `coop-kit member add` and `remove`, S-029 in S3. Until then the
  leader runs `scripts/setup-github.sh` again.
- Whether a push after the approval dismisses it: with an up-to-date
  branch, each merge of `main` would ask for a new approval. The
  `Agreement` check of S-041 decides it (B-012, S2).
- Who must approve which class of change: S-041, S2.

## How it is checked

`tools/test-kit.sh`, on the fake GitHub CLI: the ruleset of a team of
one stays as it was, a team of two gets one approval, up-to-date checks,
no code owner rule and no bypass, and a broken `team.toml` writes
nothing.

## Assumptions

None beyond the plan.

## Questions for the owner

None.
