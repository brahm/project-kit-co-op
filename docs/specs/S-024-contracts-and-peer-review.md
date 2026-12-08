# S-024 to S-028 and S-052: contracts and peer review

## Goal

Several people work on one phase at once without breaking each other.
What their parts share, an interface, a schema or an event, is a
contract with one owner, a version and a test, changed in three steps
that never break a consumer. Another person's pull request is reviewed
by the same rules as one's own, and that review can be the second
opinion of a cross review. Reports and interviews go to whoever asked,
in that person's language. The design is in
[the plan](../plan.md#skills-new-and-changed) and in the patterns at the
end of its recommendations.

The criteria apply in a project of any size; the ones about another
person only change something when `team.py size` is 2 or more.

## Acceptance criteria

### Patterns of parallel work (S-026)

- AC-1. `docs/engineering.md` has a section "Working in parallel" that
  names, one line each: vertical slices by feature, ports and adapters
  at the boundaries, the contract before the code, a change of interface
  in three steps (expand, migrate, contract), small pull requests merged
  into main often, an unfinished feature behind a flag, no central
  register edited by hand (one file per entry), and migrations named by
  their date and time.

### Contracts (S-024)

- AC-2. `docs/contracts/README.md` says what a contract is and how it is
  kept. Each contract is a folder `docs/contracts/NAME/` with a
  `contract.toml` (`version` in semantic versioning, `owner` a member of
  `docs/team.toml`, `consumers` the areas or handles that use it, and
  `test`, the command of its contract test) and its schema in the
  standard format of the platform (OpenAPI, JSON Schema, Protocol
  Buffers, GraphQL, SQL, a typed interface).
- AC-3. `scripts/check-contracts.py` fails when a contract has no
  `contract.toml`, a version that is not `MAJOR.MINOR.PATCH`, an owner
  outside the team, or no `test`; and, against the base branch, when a
  file of a contract changed and its `version` did not. `--run` runs
  the `test` of each contract and fails with its output. An empty or
  missing `docs/contracts/` passes.
- AC-4. `scripts/check-all.sh` runs the check, and the CI runs it with
  `--run` and the base of the pull request.

### Changing a contract (S-025)

- AC-5. The skill `change-contract` changes a contract in three steps:
  expand (the new form beside the old one, a minor version), migrate
  (each consumer moves, in its own pull request), contract (the old form
  goes, a major version, once no consumer uses it). Its pull requests
  name the consumers of `contract.toml`, and the change is of the
  `architecture` class of the agreement, which `agreement.py` already
  gives to `docs/contracts/`.

### Peer review (S-027, S-052)

- AC-6. The skill `review-peer-change` reviews a pull request of another
  person: it reads the change against its base without switching the
  person's own branch, reviews it by `docs/review.md` and the
  security rules, and posts the findings as one review that comments,
  never approving or requesting changes on the person's behalf. The
  person who asked decides and approves on the service. It never pushes
  to the other branch.
- AC-7. The review it posts ends with a line `Reviewed-by-agent: NAME`
  (the agent and model). When the cross review of `docs/review.toml` is
  on and cannot run on the author's machine, a peer review by an agent
  of another provider counts as its second opinion; the pull request
  says which one ran (`open-code-review`, `docs/kit.md`).

### Whoever asked (S-028)

- AC-8. `report-to-owner` reports to whoever asked: the
  `Requested-by` of the work, in the `language` that `docs/team.toml`
  gives that member, and the owner's when it names none. `interview-owner`
  interviews whoever asked. Rule 24 of `AGENTS.md` and its copies say
  the same.

## Assumptions

- A contract is described in `contract.toml` beside its schema: one file
  per contract, so two pull requests that change two contracts never
  touch the same file.
- The check runs the contract tests from the repository's own files,
  like the rest of the CI; it adds no new trust.
- A peer review comments and never approves: the approval on the
  service is a person's act, and in a team it is what the agreement
  counts.
- The cross review stays optional (`cross_review = false` by default).

## Verification

`tools/test-kit.sh` makes a project with a contract and checks each
guard of AC-3 on the mistake it exists for (no version change, a bad
version, an owner outside the team, a failing test), and that the
copies of the rules and skills are in step.
