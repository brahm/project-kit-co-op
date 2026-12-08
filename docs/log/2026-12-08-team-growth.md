### 2026-12-08: the team grows (S-029, S-034, S-035, S-049, #40)

- `coop-kit member add|remove|leader|payer` and `team.py remove`,
  `leader` and `payer` change the team for a pull request and rewrite
  CODEOWNERS. When the second member joins, the installer asks whose
  account pays the automatic review and saves the ruleset of a team at
  once; when the team shrinks to one, it says to run `coop-kit github`
  after the merge, because less protection must wait for the merge.
- `coop-kit join` and the skill `join-project` prepare a collaborator
  and a machine: who they are, the records merge driver, the rules for
  their user, and the secret when their account pays the review. Join
  stops if a file of the project changed.
- D-050, chosen by Brahm: a member may declare `days_per_week` and
  `agent`; no other field enters, so D-046 holds for contacts.
- `[review] paid_by` names the account of the review (D-031); the
  template starts it at the leader.
- Logins compare without case (B-038); `update` and `existing` refuse
  `--member` (B-016). `write-setup-wizard` separates the project's steps
  from each member's (S-035).
- Left for the coordination pull request of S3: `team.py away` and the
  use of the capacity (S-065 stays `Partial`). Not tested: the ruleset
  that `coop-kit member add` saves on GitHub, which runs the same
  `setup-github.sh` the suite tests.
