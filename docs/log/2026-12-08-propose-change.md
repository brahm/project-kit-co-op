### 2026-12-08: rule 3 in a team, and the proposal (S-022, S-023, S-042, S-059, #36)

- Rule 3 of `AGENTS.md` (template and project) gained a team section:
  the owner's part is decided by the approval of the pull request, what
  is assumed is confirmed by it, the how waits for nobody, and silence is
  never agreement. The copies in `user-level/`, `desktop/`, `README.md`
  and `LEIA-ME.md` changed with it.
- New skill `propose-change`, named by rule 2, `plan-task-set` and
  `record-decision`. A change of scope above `proposal_days`, or of the
  plan or the architecture, goes first in a pull request of records only
  (S-042).
- The `Agreement` check tells the author, after `response_days` working
  days without the leader, whom else to ask, or to tell the owner the
  proposal is late (S-059).
- D-048, assumed and then confirmed by Brahm: past `response_days`, the term beside `leader` in a
  policy counts the others but the leader and needs at least one of
  them. The plan read `all` with the leader in it, which made the way
  round a silent leader impossible; a first version opened that way at
  once, and the test of a team of three showed it let one collaborator
  agree to a change of scope.
- Left undone: the notice of `status.py` for a late proposal (S-059 stays
  `Partial`) goes with S-060 in the next pull request of this phase.
