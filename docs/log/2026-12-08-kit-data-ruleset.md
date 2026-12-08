### 2026-12-08: the ruleset of kit-data on a personal repository (#32)

- `setup-github.sh` failed on this repository with "Actor GitHub
  Actions integration must be part of the ruleset source or owner
  organization": GitHub takes an app as the bypass of a ruleset only in
  a repository of an organization.
- Brahm chose to block deletion and force pushes of `kit-data` on a
  personal repository, which needs no bypass (D-047). `forge.py` asks
  GitHub who owns the repository and keeps the full ruleset, with
  GitHub Actions and the admins as its only bypass, for organizations.
- Left undone: Brahm runs `scripts/setup-github.sh --no-token` again
  after the merge (B-034).
