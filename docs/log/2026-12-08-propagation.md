### 2026-12-08: the notice of an agreed change (S-045, S-047, B-010, #35)

- `forge.py` gained `comment` (posts the CI's comment on a pull request,
  or updates its own), `open_prs`, `files` and `label` (B-010).
- In a team, the `Agreement` check keeps one comment on the pull request
  with each class, who must agree and the assumed decisions that
  approving confirms (S-047, D-019).
- `propagation.yml`: after a push to `main` that holds a class, each open
  pull request that changes one of the same files gets a comment and the
  label `needs-sync`; the label comes off once the pull request has
  `main` in its history (S-045).
- Assumed, in the spec S-045: a pull request is affected when it changes
  a file the agreed change changed.
- `synced` runs on `pull_request_target`, so it can take the label off a
  fork's pull request; it runs the base branch's script and reads the
  pull request's commits only as data.
- Left undone: nothing of these rows. The check at the sync, which fails
  on a row that left the scope or a replaced decision, is S-017 (S3).
- The check failed on this pull request: the base's `agreement.py` did not
  know `--comment`. The workflow now passes the flag only when the base's
  script lists it, and lesson L-003 records the skew, which had already
  failed #34.
