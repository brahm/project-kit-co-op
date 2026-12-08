# Sessions, one file per member

`scripts/sessions.py record`, run by the agent's hook at the end of every
turn, writes here how the agent worked in each session: one file per
member of [the team](../../team.toml), `HANDLE.tsv`, and one row per
session in it. Each person's pull requests change only their own file,
so two of them never conflict here. The dashboard adds every file up.

No prompt or reply text is kept. `record_sessions = false` in
`docs/team.toml` turns the record off for the whole team. A
session whose member the kit cannot tell (`scripts/team.py who` names
nobody) goes to `unknown.tsv`.
