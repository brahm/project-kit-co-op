### 2026-12-08: maintenance of S2 (B-026, B-030, B-031, B-033, #38)

- The review fingerprint is now the `git patch-id --stable` of the diff
  with its usual context: a merge of main still leaves it alone, and an
  added line moved in its file now needs a new review (B-026). Its test
  failed with the old fingerprint first.
- The records driver gained tests for a row deleted on one side and
  changed on the other, a row deleted on one side only, and differing
  headers (B-030, the part of the tests).
- `fragments.py history` folds a section of the same version marked
  (unreleased) instead of refusing it (B-031).
- B-033: `setup-github.sh` checks the project's team file with the kit's
  own `team.py`, so a project's older copy no longer decides the
  ruleset, and a team that does not pass the check still saves none (a
  first try read only the size, and test-kit caught that it saved a
  ruleset for a team whose leader was not a member); `install.sh`
  prints a looked-at leader without control characters; `team.py
  codeowners --write` keeps the lines written by hand and leaves out
  notes whose owner is not a member or whose path would break the file;
  `checks.yml`, `dashboard.yml`, `agreement.yml` and `propagation.yml`
  pin their actions by commit.
- Left undone: the helpers written in several scripts (the other half of
  B-030) move to S3 as B-035, since S3 rewrites several of those scripts.
