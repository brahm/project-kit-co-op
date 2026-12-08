---
name: split-work
description: Use in a team (more than one member in docs/team.toml) when a phase is about to start or a new project is planned (start-project runs it), and whenever the items of a phase are too large or too tangled to be done in parallel. Breaks the phase into items that fit one session and one pull request, each with its area and its dependencies, with the common base first.
---

# Split the work of a phase

Several people and agents move at once only when the work comes in
closed pieces. Alone, the inventory's rows are enough: this skill does
not apply.

## 1. Read the phase

The rows of the phase in `docs/inventory/`, its line in
`docs/roadmap.md`, the decisions and the architecture they touch. Ask
the owner only what the records cannot answer (rule 3).

## 2. Break it into items

Each item:

- fits one agent session, or a few, and ends in one pull request of
  the size `docs/working-agreements.md` names;
- says in `area` the part of the code it touches, so that two items of
  one area go to one person and `overlap.py` can warn of the rest;
- names in `depends` the items it needs done first, never a circle
  (`check-records.py` refuses one).

What several fronts use (a data schema, a contract in
`docs/contracts/`, the authentication) comes out first, in few items,
and the parallel fronts depend on them. An item too large for one pull
request becomes two rows; a row that only splits another keeps its
scope, so no change of scope is asked for.

## 3. Propose it

The new rows and the changed `area` and `depends` go in a pull request
of their own, before any code. A new row in scope is the `scope` class
and waits for the agreement `team.toml` names (`propose-change`). Then
`distribute-work` gives the items their owners.

## Report

The items, by area, with their dependencies and the base that comes
first, and what you could not split, with why.
