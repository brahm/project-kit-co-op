# S-045 and S-047: the notice of an agreed change, and the comment of the check

## Goal

Whoever has a pull request open learns that `main` received an agreed
change that touches their work (D-013), and whoever approves a pull
request sees the assumed decisions that the approval confirms (D-019).
The design is in [the plan](../plan.md#how-the-change-reaches-the-others).

## Acceptance criteria

- AC-1. In a team, `agreement.py check --comment --pr N` keeps one
  comment of the CI's account on the pull request: each class, who must
  agree and whether they did, and the decisions the change adds as
  assumed. It updates the same comment on every run, and when no class
  is left it says so instead of posting a new one.
- AC-2. A comment that cannot be posted (a fork's read-only token) is
  reported and leaves the verdict of the check as it is.
- AC-3. After a push to `main` that holds a class, `agreement.py notice`
  comments on each open pull request into `main` that changes one of
  the files the push changed, names those files, and puts the label
  `needs-sync`. A push that holds no class warns nobody.
- AC-4. On a push to a pull request with `needs-sync`,
  `agreement.py synced` takes the label off when the head has the base
  in its history, and leaves it otherwise.
- AC-5. In a team of one, nothing is posted and no label is put.
- AC-6. Both jobs run the scripts of the base branch and read the pull
  request's commits only through git (`propagation.yml`).

## Out of scope

- The check that fails when a pull request cites a row that left the
  scope or a replaced decision, at the sync: S-017, phase S3.
- The list of what was agreed in `status.py` (S-044), the next pull
  requests of S2.

## Assumptions

- A pull request is affected when it changes a file the agreed change
  changed. A change of the rules reaches the others anyway, because the
  checks read them from the base branch.
- The notice goes to the pull requests into the branch that received
  the push, `main`.
