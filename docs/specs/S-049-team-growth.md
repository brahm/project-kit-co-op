# S-029, S-034, S-035, S-049 and S-065 (capacity): the team grows

## Goal

A collaborator and a machine join a team project, and the team changes
(a member joins or leaves, another leads, another account pays the
review), without anyone sharing a credential (D-028, D-031) and with
`main` protected for the size of the team (D-017, D-049). The design is
in [the plan](../plan.md#capacity-and-quota).

## Acceptance criteria

- AC-1. `team.toml` accepts `days_per_week` and `agent` in a member, and
  `[review] paid_by`, a member; `team.py check` refuses any other member
  field, a number of days outside (0, 7], an agent that is not a name,
  and a payer who is not a member (S-065, S-034, D-050).
- AC-2. `team.py remove`, `leader` and `payer` change the file and
  rewrite `.github/CODEOWNERS` when it exists. `remove` refuses the
  leader and the payer, and drops a deputy line that named the member.
  A new leader who was the deputy is no deputy any more (S-049).
- AC-3. `install.sh member add|remove|leader|payer LOGIN [DIR]` runs
  them for a pull request. When the team grows from one to two it asks
  whose account pays the review and saves the ruleset of a team on
  GitHub at once; when it shrinks to one it says to run `coop-kit
  github` after the merge (S-049, S-034).
- AC-4. `install.sh join [DIR]`, in a clone, checks the tools and that
  `team.py who` names the collaborator, installs the records merge
  driver, offers the rules for the user, tells the payer to save the
  secret, and changes no file of the project; it stops if one changed.
  The skill `join-project` says the same for an agent (S-029).
- AC-5. `write-setup-wizard` separates the project's steps from each
  member's, so a new member runs only theirs (S-035).
- AC-6. Logins are compared without their case wherever they decide an
  agreement, and two handles that differ only by case are refused
  (B-038). `update` and an `existing` run on a project with the kit
  refuse `--member` (B-016).

## Out of scope

- `team.py away`, the queue in `status.py` and the dashboard's use of
  the capacity: S-065 and S-020 in the coordination pull request of S3.
  S-065 stays `Partial` until then.

## Assumptions

- A member without `days_per_week` counts as 5 days, and without
  `agent` as Claude.
- The ruleset is saved at once only when the team grows: more
  protection before the merge is harmless, less is not.
