### 2026-12-08: maintenance of S3 (B-021, B-032, B-035, B-036, B-037, B-039, B-040, B-041, #43)

- B-021: the review workflow reads the fingerprint of the change from
  its last comment and does not run the model while it is the same; the
  check keeps that review's verdict.
- B-036: a proposal waits from its last opening, reopening or exit from
  draft (`forge.opened`), for the state report and the dashboard.
- B-039: `agreement.waited` stops where the history stops, and the
  dashboard loads the waiting and the past proposals apart.
- B-032: the records driver hands to git licence lines both sides
  changed and text that is not UTF-8, splits rows on `\n` only; `ids.py
  renumber`, `sessions.py` and `records.py migrate` write through no link.
- B-037: every action of the workflows is pinned to a commit.
- B-035 dropped by D-051 (assumed): the scripts keep their own helpers,
  since the workflows run several of them alone.
- B-041: `phases.tsv` is classed by row (a status or a date waits for
  nobody); the dashboard is rebuilt on weekday mornings; a refused
  `kit-data` ruleset is reported on its own; `agreement.check` left
  `main`, and `agreed` and `waited` share one walk of the log.
- B-040: `tools/test-kit.sh` builds the dashboard of the crew (the cards
  and the stalled risk), runs the steps of `agreement.yml` and
  `propagation.yml` as written, and checks the ruleset that `coop-kit
  member add` saves for a team of two.
