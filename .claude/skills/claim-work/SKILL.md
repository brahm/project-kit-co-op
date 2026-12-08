---
name: claim-work
description: Use in a team before the first change of an item of the inventory - the person asks to take an item, the session starts with "Your next item", or plan-task-set reaches an item that is not claimed yet. Claims it with team.py claim, which pushes the branch item/ID so that git refuses whoever comes second, and refuses an item of another owner, an item with an open dependency and a claim above the limit of items in progress.
---

# Claim an item

Who is doing what right now lives in the branches and the pull requests,
not in the files (D-011). The claim is atomic with no server: the branch
of an item has a fixed name, `item/s-012`, its first commit is the
claim, and git refuses the second push of that name. Alone, a branch of
any name is enough: this skill does not apply.

## 1. Choose the item

The session's state names your next item, or the ready ones without an
owner. A ready item is open, has no owner or is yours, and depends on
nothing that is not done. Do not take an item of another person: ask
the leader to move it (`distribute-work`).

## 2. Claim it

`python3 scripts/team.py claim ID`, in a clone with nothing left to
commit. It fetches, checks the item, your claims against the limit of
`docs/working-agreements.md`, and the claims of others, then creates
`item/id` (the id in lower case) from `main` with a first commit that
writes you as its `owner`, pushes it without force and opens a draft
pull request when the service's CLI is signed in.

When it refuses, it says why: another claim (it names whose), an open
dependency, the limit, another owner, an item of a later phase. Take
another ready item; never
push the same name by force, and never claim for someone else.

## 3. Work on it

The work goes on in `item/id` and its pull request, which says what is
done as it advances. `python3 scripts/overlap.py` names the other work
under way in the same files or rows: talk to that person before you go
deep. Mark the pull request ready when the item is done; its merge, or
the item done on `main`, ends the claim.

## Report

The item, its branch and pull request, or why the claim was refused
and what you took instead.
