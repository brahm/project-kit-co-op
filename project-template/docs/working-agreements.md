# Working agreements

How the people of this team work together. They hold only with more than
one member in [team.toml](team.toml), and change like the rules, in a
pull request of the `rules` class. Who must agree to each kind of change,
and how long the leader has to answer a proposal, stay in `team.toml`,
because the `Agreement` check reads them there.

| Agreement | Value | Why |
| --- | --- | --- |
| Size of a pull request | One item of the inventory, about 400 changed lines of code at most | One person reviews it in one sitting, and two pull requests rarely touch the same lines |
| Time to review | One working day from the request | The author goes on with the next ready item meanwhile; a wait longer than this shows in `status.py` |
| Items in progress per person | 2 | `claim-work` refuses a third claim, so nobody holds work that others could take |

Change a value here, with its reason, when the team learns that another
serves it better. `split-work` sizes the items by the first row,
`distribute-work` respects the last.
