# S-044, S-046 and S-060: what was agreed, whose turn it is, and the wait

## Goal

Each member's agent learns at the start of a session what was agreed
on `main` and what waits for its member, and the dashboard shows the
team who has to answer and whether the proposals wait too long (D-013,
D-023). The design is in [the plan](../plan.md#how-the-change-reaches-the-others).

## Acceptance criteria

- AC-1. In a team, `status.py` lists the first-parent commits of
  `origin/main` that hold a class since the last session of this clone
  (kept in the git directory), or since the base of the branch when that
  is older, with their classes and the files of the branch they touch
  (S-044).
- AC-2. It says which open pull requests wait for the approval of the
  member of the session, and which of the member's own wait for others,
  with their age in working days and, past `response_days`, the step of
  `propose-change` to follow (S-059).
- AC-3. The comment of the `Agreement` check ends with a hidden line of
  the missing classes and the approvals, which `agreement.py waits`
  reads; who can move a pull request follows the policy and D-048.
- AC-4. The dashboard lists each waiting proposal in Your turn, with who
  can move it and its age (S-046), and raises the risk of stalled
  proposals when three or more in 30 days waited past `stale_days`,
  with the median wait per class and the two ways out (S-060).
- AC-5. In a team of one nothing of this is shown, and a service that
  does not answer leaves one line, never a failure.

## Out of scope

- Choosing the person in the browser: Your turn lists every waiting
  proposal with the names of who can move it; the view per person is the
  team dashboard (S-066, S-3 and later).

## Assumptions

- A proposal is a pull request whose check found a class; its wait runs
  from its opening to its merge, in working days.
- `status.py` shows at most the 50 newest agreed commits.
