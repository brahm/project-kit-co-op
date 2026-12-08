### 2026-12-08: what was agreed, whose turn it is, and the wait (S-044, S-046, S-059, S-060, #37)

- `agreement.py` gained `agreed` (the commits of a branch that hold a
  class), `waits` (the open pull requests that wait, read from the
  comment of their check, which now ends with a hidden state line),
  `movers` (who can move one, by the policy and D-048) and `waited` (the
  wait of the merged ones). `forge.open_prs` returns the number, title,
  author and opening date.
- In a team, `status.py` lists what was agreed since the last session of
  the clone or the base of the branch, what it touches of the branch,
  and the proposals that wait for the member or that they wait on, with
  the step of `propose-change` past `response_days`. This closes S-059.
- In a team, the dashboard shows each waiting proposal in Your turn and
  the risk of stalled proposals with the median wait per class.
- Left undone: choosing the person in the browser belongs to the team
  dashboard (S-066), later in the plan.
