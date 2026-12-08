# S-040 and S-041: the classes of a change, and the Agreement check

## Goal

A change holds only with the agreement its classes ask for (D-013,
D-018). The check finds the classes in the diff, without trusting what
the author declares, and compares the approvals of the pull request
with the policy of `docs/team.toml` read from the base branch. The
design is in [the plan](../plan.md#how-a-change-gets-the-agreement-and-spreads).

## Acceptance criteria

- AC-1. `scripts/agreement.py classes --base REF [--head REF]` prints,
  one a line and sorted, the classes of the change from the merge base:
  `scope` (an inventory row that enters or leaves, a changed `scope` or
  `phase`, a new row of `scope.tsv`, `docs/goals.md`), `decision` (a new
  decision that is not assumed, a changed status), `assumed` (a new
  decision whose status says assumed), `plan` (`docs/roadmap.md`, the
  phases, the forecast), `architecture` (`docs/architecture.md`,
  `docs/contracts/`), `rules` (the files of the agents, `.github/`,
  `scripts/`, `docs/team.toml`, `docs/review.toml`), `review_account`
  (the field `paid_by`) and `dependency` (a known manifest file).
- AC-2. `agreement.py check` prints each class with who must agree,
  and fails while one is missing. The approvals come from the service
  (`forge.approvals`), or from `--approved` in a test. With one member
  it asks nothing of the service and passes.
- AC-3. `.github/workflows/agreement.yml` runs on every pull request
  and every review, from a checkout of the base branch, and reads the
  pull request's commits only through git. `setup-github.sh` makes
  `Agreement` a required check when the workflow exists.
- AC-4. The required checks of the ruleset are satisfied only by
  GitHub Actions (`integration_id`), so a status of the same name posted
  by a collaborator does not count (B-022, security lead S-004).
- AC-5. In a team, a push after an approval dismisses it and the last
  push needs an approval of someone else (B-012, S-005).
- AC-6. The automatic review reads `AGENTS.md`, `docs/review.md` and the
  review skills from the base branch (B-024, S-007).

## Out of this item

- The comment that lists the assumed decisions (S-047) and the notice
  to the affected pull requests (S-045): they need `forge.py` to post a
  comment (B-010), the next pull request.
- The time the leader has to answer (S-059).

## How it is checked

`tools/test-kit.sh`, in the team of two: a branch that changes
`AGENTS.md` and adds an assumed decision is classed `assumed,rules`; the
check fails with no approval, passes with the leader's for Bia's change,
and fails for the leader's own change while no peer approved the
assumed decision. The ruleset asserts carry `integration_id` and the
dismissal of stale approvals in a team.

## Assumptions

- The manifests of dependencies are a fixed list of the common ones;
  a project with another adds its name to `MANIFESTS`.
- B-013 closes with this item: in a team, a change of the rules class
  now waits for the leader through the `rules` policy.

## Questions for the owner

None.
