### 2026-12-09: the landing page published (S-079, S-081, #72)

- The owner asked to publish the site and to bring the documentation to
  1.0. GitHub Pages holds one site per repository, and the Dashboard
  workflow already published the dashboard under `dashboard/`, so the
  same workflow now builds the landing page at the root before it. A
  second workflow deploying to Pages would have replaced the other's
  site at each run. It runs again when the sources of the page change
  (site/, the build, HISTORY, README, the manuals, the skills).
- README, LEIA-ME and site/README say the kit is at 1.0.0, that GitLab,
  Gitea and a real team are tested by the community (D-057), and point
  to the site and the issues.
