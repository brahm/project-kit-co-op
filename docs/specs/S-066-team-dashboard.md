# S-066 to S-069: the dashboard for a team

## Goal

The dashboard answers three more questions when the project has more
than one member: who is on what, who takes what, and what waits for each
one (D-024). It keeps no state of its own and acts in two levels (D-026):
published, an action becomes a sentence for the agent and a link to the
service; local, `dashboard.py --serve` applies it through the git and
the login of whoever opened it. The design is in
[the plan](../plan.md#the-dashboard-for-a-team) and in the prototype of
the branch `prototype/painel-do-time` (D-029).

A project of one member keeps today's dashboard: every criterion below
applies only when `team.py size` is 2 or more.

## Acceptance criteria

### Today (S-066)

- AC-1. "Now in the team" has one line per member: the items they claim
  (open branches `item/ID`, `team.claims`), the date of the last commit
  of each, their last session, and their next ready item
  (`team.ready` filtered by owner). A member away shows the date of
  return. Nobody fills anything in: it is read from the branches, the
  pull requests and `docs/sessions/`.
- AC-2. The Team sign takes the place of the Cost sign: members active
  of all, members away, ready items without an owner and stalled claims
  (`stale_days`), with a link to the Distribution view.
- AC-3. The sentence of the project speaks of the team ("The team closed
  N items in 7 days").
- AC-4. A selector "Who is looking" lists the members; the choice is
  remembered in the browser (localStorage) and filters "Your turn" to
  that person. With nothing chosen, "Your turn" shows everyone's turn,
  each with its name.

### Distribution (S-067)

- AC-5. A fourth view, Distribution, between Today and Scope. On top,
  the agent's suggestion (`team.suggest` for the phase in progress),
  each line with the item, the owner proposed and the reason (area,
  load), and one sentence to paste: "Distribute the items like this:
  ...".
- AC-6. Below, a board with one column per member and a column of
  ready items without an owner. Each card shows the item, its state,
  its open dependencies, and whether it is claimed. Each column shows
  the open work of the person against their capacity to the end of the
  phase (`days_per_week`), with a warning above it.
- AC-7. Published, each action on a card (take, give back, move to
  another person) builds a sentence for the agent; the approval of a
  pull request is a link to its page on the service (`forge.py`, B-011),
  and a claimed item links to its draft.

### Local (S-068)

- AC-8. `dashboard.py --serve [--port N]` serves the dashboard on
  127.0.0.1 only and prints its address with a token made for this
  run. It refuses to start in a session without a terminal of a person
  (CI, no git login) with a message.
- AC-9. In the local mode the actions of AC-7 are applied: take
  (`team.py claim`), give back (`team.py` hands the item back by a pull
  request of the plan class), distribute (`team.py suggest --write` on a
  branch and a pull request), approve (`forge.py approve`). Each action
  is a POST that carries the token; a request without it, with another
  `Origin` or `Host`, or of another method, is refused with 403. Nothing
  the person could not do by hand: the agreement and the checks hold.
- AC-10. The page is generated again after each action, and the
  server stops with Ctrl-C.

### Cost and trust (S-069)

- AC-11. The pace of the team: items done per week for the last 8
  weeks, and the medians of the last 30 days of the working days from
  claim to done (the claim commit on main), from ready to merge (the
  wait for review) and of the wait for agreement (`load_waits`).
- AC-12. The load per person: items in hand, open work against capacity
  to the end of the phase, sessions in 7 days. No ranking and no cost
  per person (D-028).
- AC-13. Findings per agent: the findings of the reviews of the last 30
  days by the agent that wrote the change (`Agent:` line of the pull
  request), never by person.

## Assumptions

- The selector of AC-4 is a filter of the page, not a login: the
  published page is the same for everyone.
- The suggestion of AC-5 is computed when the page is generated, after
  the merge; it can be a day old, as the rest of the page.
- The warning of AC-6 marks a member whose open items per day of
  `days_per_week` pass half again the team's mean, with more than one
  item: the inventory gives no estimate per item, so the count stands
  for the work.
- Giving an item back in AC-9 is the owner set to `-` in a pull
  request, which the `plan` class covers (S-064).

## Verification

`tools/test-kit.sh` builds the dashboard of the crew scenario (two
clones, a fake forge) and checks each criterion on the page;
`--serve` is checked with requests without a token, with another
origin and with the token, on a local remote.
