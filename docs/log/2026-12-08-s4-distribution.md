### 2026-12-08: the Distribution view (S-067, B-011, #48)

- In a team the dashboard has a fourth view, Distribution, as Brahm chose
  on the prototype (D-029): the agent's suggestion on top, with the
  sentence that asks the agent to write it, and below one column per
  member and one for the items without an owner, with the open items of
  the phase in progress.
- Each card shows the state, whether it is claimed and the page of its
  draft, the dependencies still open, and a sentence for its action:
  claim, give back, or redistribute. The approval of a proposal that
  waits for agreement is a link to its page, in "Your turn". The Team
  sign of Today now links here.
- B-011 closed: the addresses come from `forge.open_prs`, which now gives
  the branch of each pull request beside its page.
- Assumed, in the spec: a column is marked when its open items per day
  of capacity pass half again the team's mean, since the inventory has
  no estimate per item.
