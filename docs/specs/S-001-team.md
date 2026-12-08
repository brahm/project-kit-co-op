# S-001, S-002: the team, `docs/team.toml` and `scripts/team.py`

## Goal

A project made from the kit says who is in it, who leads it and who
gives the agreement for each class of change, in one file the scripts
read (D-017, D-013). With one collaborator nothing changes for them; the
same file takes a second person without changing format.

## Acceptance criteria

- AC-1. The template has `docs/team.toml` with `leader`, one
  `[[member]]` per person (`handle`, the login on the repository
  service; `language`; `timezone`; no contact such as an e-mail, D-046), and an
  `[agreement]` table with the policies of the plan: `scope`,
  `decision`, `plan`, `architecture`, `rules`, `review_account`,
  `dependency`, `assumed`, and the days `proposal_days`,
  `response_days` and `stale_days`.
- AC-2. `init-project.sh` fills it with one member, the leader: the
  handle comes from `--leader`, otherwise the owner of `--repo`,
  otherwise the git user's name made into a handle; the language and the
  time zone are the owner's. A handle that is not a valid login stops
  the script before any file changes.
- AC-3. `team.py check`, run by `check-all.sh`, fails and names the
  problem when: the file does not parse; the leader is not a member; a
  handle is invalid or repeated; a time zone is unknown; a policy is not
  made of `leader`, `all`, `majority` or `peers:N` joined by ` or `; a
  class is missing or unknown; a number of days is not a whole number of
  zero or more; a member has a field other than `handle`, `language`
  and `timezone`.
- AC-4. `team.py who` prints the handle of the collaborator of the
  session: `COOP_KIT_MEMBER`, otherwise the login of the service's CLI
  (through `forge.py`). Each must be a member; otherwise it says so and
  exits 1.
- AC-5. `team.py agreement CLASS --author H` says who must give the
  agreement for a change of that class by H, in words with the handles.
  With `--approved A,B` it exits 0 when those approvals satisfy the
  policy and 1 when they do not. `leader` holds when the leader is the
  author or approved; `all` when every member but the author approved;
  `majority` when more than half of the members but the author did;
  `peers:N` when N members other than the author did, or all of them when there are fewer. A policy with
  nobody to ask (a team of one) holds.
- AC-6. `team.py codeowners` writes `.github/CODEOWNERS`: the files
  that judge a change (the workflows, the review's scripts, skills and
  rules) and `docs/team.toml` belong to the leader. `init-project.sh`
  uses it, so the file comes out as before for a team of one, plus
  `docs/team.toml`.
- AC-7. In the template's `AGENTS.md` and the user-level rules, "the
  owner" reads as the leader of `docs/team.toml`, and a report goes to
  the person who asked for the work.

## Out of this item

- The team section of `AGENTS.md` and the three levels of rule 3 with
  several collaborators: S-022, in S2.
- Detecting the class of a change and the `Agreement` check in the CI:
  S-040 and S-041, in S2.
- `install.sh --leader --member` and `coop-kit member add`: S-004 and
  S-029.
- The protection of `main` by the size of the team: S-003.
- The time for the leader to answer (S-059, S2). With `all` meaning all
  the others, the leader among them, `leader or all` asks the leader of
  anyone else; S-059 adds that after `response_days` the others suffice.
- The desktop instructions: a Claude Project without a repository has
  one collaborator (D-022), so its copy of the rules keeps "the owner".

## How it is checked

`tools/test-kit.sh`: the filled template passes `team.py check`; a step
breaks the file one way per AC-3 line and expects the message; `who`
by the variable, and refused for a stranger or a session not signed in; `agreement`
on a team of three for each policy, with the author as leader and as
a peer, and on a team of one; `codeowners` gives the file the installer
test already checks.

## Assumptions

- A member's line holds no contact: Brahm chose to expose no contact
  information, so the e-mail of D-042 is gone and the session is known
  by the variable or the service's login (D-046, which replaces D-042).
- "The owner" stays the word of the rules and the skills; one sentence
  of `AGENTS.md` says that it means the leader, instead of replacing
  the word in every page (D-043, confirmed by Brahm).

## Questions for the owner

None.
