# Glossary

> The words of Project Kit Co-op: what each means here, and the word not to use for it.

Tags: vocabulary
Updated: 2026-12-07

## What we know

| Word | Meaning here | Not to be confused with |
| --- | --- | --- |
| Owner | Who decides and approves this project (Brahm) | The leader, a role inside a project that uses the kit |
| The original | Project Kit, the kit of one person, at brahm/project-kit; the Co-op kit is made from its version 1.22.0 and follows it (D-030, D-034) | The Co-op kit, which is separate and has its own version |
| Co-op kit | Project Kit Co-op, the kit of a team, at brahm/project-kit-co-op; its command is `coop-kit` (D-033, D-035) | The kit installed at the root of this repository, which is the original and runs this project |
| Leader | The collaborator who has the final word on goal and scope in a project that uses the kit; named in `docs/team.toml` | The owner of this project |
| Collaborator | Each person listed in `docs/team.toml`, with the coding agent they prefer | An outside contributor, who sends a PR without being in the team |
| Agreement | The approval of the pull request by whoever the policy asks for, verified by the `Agreement` check (D-018); "de acordo" in the owner's Portuguese | An ordinary code review, which every PR gets |
| Proposal | An open PR that changes scope, decision, plan, contract or rule and waits for the agreement | Something already on `main`, which only holds what was agreed |
| Change class | The type the check gives a PR by what the diff touches, which defines who gives the agreement | A label put by hand |
| Repository service | GitHub, GitLab or Gitea (D-016) | Git, which the three host |
| Signal | The branch with the id of the row and the draft PR, which say who took a piece of work | A lock in a file of the repository, which was dropped (D-011) |
| Owner of an item | Who will do an item, in the column `owner` of the inventory, set by the leader when distributing or by the collaborator when taking it (D-025) | The signal, which says who is doing it now |
| Ready item | An item with no open dependency, which has no owner or belongs to whoever asks | An item that is done, with status `Done` |
| Claim | The first commit of the branch of fixed name of an item (`item/S-012`), which git refuses to whoever comes later | The distribution, which is the leader's and goes in a PR |
| Capacity | The days per week a collaborator declares in `docs/team.toml` (D-028) | The quota of their subscription, which the kit does not read |
| Local dashboard | The dashboard opened with `dashboard.py --serve` on the collaborator's machine, which acts through the git of whoever opened it (D-026) | The published dashboard, which only builds the sentence for the agent |
| Fragment | One file per record entry (HISTORY, log), assembled later on `main` | A line edited straight in the shared file |

## Related

- [The brain and its method](README.md)
