# S-016 to S-020 and S-065: coordinate the work of a team

## Goal

In a team, each person sees at the start of a session what is theirs to
do and what the others are on, takes an item so that nobody else takes
it by mistake, hands it over when they stop, and keeps their branch
current with `main`. Git alone holds this live state, so it works in a
cloud session too, with no call to the service (D-011, D-028).

## Acceptance criteria

- AC-1. `team.py claim ITEM` fetches, then refuses an item that is not
  open, an item of another owner, an item with an open dependency, an
  item already claimed, a claim above the items in progress per person
  of `docs/working-agreements.md` (2 by default) and a clone with
  changes not committed. Otherwise it creates `item/ITEM` from
  `origin/main`, whose first commit `Claim ITEM for HANDLE` sets the
  owner, and pushes it without force: when someone came first, git
  refuses the push and the local branch is removed. A draft pull
  request is opened when the service answers; the branch is the claim
  without it (S-016).
- AC-2. `team.py away --until DATE` pushes the signal branch
  `away/HANDLE/DATE`, holding nothing but `main`; `team.py back` deletes
  it. `team.py suggest` leaves out who is away (S-065).
- AC-3. `scripts/overlap.py` names the branches pushed to origin that
  change a file or an inventory row this branch changes too, leaving out
  merged branches, the signal branches and the files git joins by
  itself (S-018).
- AC-4. In a team, `status.py` opens the session with the person's next
  ready item, or the ready ones without an owner, then who is on what,
  who is away, the claims with no commit for `stale_days` working days,
  who holds more than the limit (shown to that person and the leader)
  and up to three overlaps. `close-task-set` ends its report with the
  next item (S-020).
- AC-5. `handoff-work` writes the handoff note in the pull request of
  the item; `sync-with-main` merges `main` in, never rebases, and solves
  conflicts by rule (S-017, S-019).
- AC-6. A clone where no session ran gets the records merge driver at
  the claim (B-027), and `ids.py check` counts a branch stacked on
  another from where they parted (B-029).

## Assumptions

- The claim's draft pull request is a courtesy: the branch alone is the
  claim, so a service out of reach never blocks the work.
- The limit counts claims, the `item/*` branches, not the owners of the
  inventory, since an owner given by `distribute-work` is a plan, not
  work in progress.
- `sync-with-main` merges instead of rebasing, since a rebase of a
  branch others may have needs a force push, which the team's ruleset
  refuses.

## Verification

`tools/test-kit.sh`, step "A team of two on one remote", on two clones
of a local remote: a claim and its draft, a second claim, an open
dependency, the limit, a push the remote refuses, a dirty clone, away
and back, the overlap, the state of the session with a stalled claim,
and a branch stacked on another for `ids.py`.
