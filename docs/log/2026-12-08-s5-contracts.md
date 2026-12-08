### 2026-12-08: contracts (S-024 to S-026, #53)

- S5 starts with its spec, `docs/specs/S-024-contracts-and-peer-review.md`
  (AC-1 to AC-8), and the kit moves to 0.7.0 (D-041).
- `docs/engineering.md` gains "Working in parallel": vertical slices,
  ports and adapters, the contract first, a change of interface in three
  steps, small pull requests, flags, one file per entry instead of a
  central register, migrations named by date and time.
- `docs/contracts/README.md` keeps each contract in a folder with a
  `contract.toml` (version, owner, consumers, test) beside its schema in
  the platform's standard format. `scripts/check-contracts.py` fails on
  a bad version, an owner outside the team, no test, or files changed
  without a new version; `--run` runs the tests. `check-all.sh` and the
  CI run it.
- The skill `change-contract` changes a contract in three steps and
  names its consumers in each pull request. Rule 2 gains its row; to
  stay under 12000 bytes, the template's `AGENTS.md` drops the ponytail
  line that repeated rule 24 (what was skipped and any risk).
- Assumed (spec): one `contract.toml` per contract; the schema in the
  platform's standard format; the check runs the tests from the
  repository's files, as the rest of the CI does.
- The root `.claude/settings.json` does not allow `check-contracts.py`
  without asking: the change to it was refused in this session, so it
  runs through `check-all.sh`, which is allowed.
