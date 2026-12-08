### 2026-12-08: the Agreement check (S-040, S-041, #34)

- `scripts/agreement.py` classes a change by its diff against the base,
  never by what its author declares, and `.github/workflows/agreement.yml`
  runs it from a checkout of the base branch on every pull request and
  every review. `setup-github.sh` makes `Agreement` a required check.
- Three security leads of the S0 audit are fixed: the required checks
  count only from GitHub Actions (S-004, B-022), a push after an
  approval dismisses it in a team (S-005, B-012), and the automatic
  review reads its instructions from the base branch (S-007, B-024).
  B-013 closes too: a change of the rules class now waits for the leader.
- Assumed: a push dismissing the approval follows D-018 (main only holds
  what was agreed); the manifests of dependencies are a fixed list.
- Left undone: the comment listing the assumed decisions (S-047) and
  the notice to affected pull requests (S-045), next with B-010.

The first run of the check failed on this pull request itself: the base
branch had no `scripts/agreement.py` yet. The workflow now passes with a
notice when the base has no checker, since no agreement is in force there.
