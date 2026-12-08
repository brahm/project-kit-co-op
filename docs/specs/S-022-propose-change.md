# S-022, S-023, S-042 and S-059: rule 3 in a team, and the proposal

## Goal

In a team, the part of rule 3 that belongs to the owner is decided by
agreement (D-018, D-019), a large change of scope is agreed before its
code (D-018), and a silent leader does not stop the team (D-023). The
design is in [the plan](../plan.md#the-path-of-a-change-of-scope).

## Acceptance criteria

- AC-1. Rule 3 of `AGENTS.md` keeps its three levels and adds a team
  section of at most fifteen lines: what needs agreement, what is
  assumed and confirmed by the approval, and the how (S-022). The copies
  of the rule change with it.
- AC-2. The skill `propose-change` says how to find the classes and who
  must agree, where the proposal goes, what goes on meanwhile and how
  to wait without going around the check (S-023). `record-decision` and
  `plan-task-set` send to it in a team.
- AC-3. A change of scope above `proposal_days`, or of the plan or the
  architecture, goes first in a pull request of records only, and the
  work cites it (S-042, in the skill).
- AC-4. Until `response_days` working days since the pull request was
  opened, a policy that names the leader waits for the leader. After
  them, its other term counts the others but the leader and needs at
  least one of them, the `Agreement` check names them, and when only
  the leader can agree it tells the author to tell the owner that the
  proposal is late (S-059, D-048).

## Out of scope

- The notice of `status.py` to the author of a late proposal: it comes
  with the wait of the proposals (S-060), in the next pull request of S2.
  S-059 stays `Partial` until then.

## Assumptions

- The age of a proposal counts from the opening of its pull request, in
  working days from Monday to Friday, without holidays.
- The check shows the advice when it runs (a push, a review); it is not
  scheduled.
