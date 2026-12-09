### 2026-12-09: the team manual, and the manuals shown on the landing page (#77)

- Asked by Brahm: a new page of the manual that teaches how to add
  collaborators and run a project with the Co-op kit, with animations,
  diagrams and walkthroughs on an example project. Then, in the same
  thread: give the manual more weight on the landing page, so that a
  visitor who skims still sees it.
- The page is `site/manual/time/index.html` and
  `site/en/manual/team/index.html`, built by `tools/build-site.py` like
  the guides, so its two languages must keep the same shape. It follows
  PetAgenda, a booking app for a pet grooming shop, and four people:
  Ana leads, Bia and Caio join in chapter 1, Dani in chapter 8. Eight
  chapters (build the team, join, divide the phase, take an item, agree
  on a change, review and merge, holiday and handoff, someone arrives or
  leaves), then the daily loop, a cheat sheet of what to say and the
  skill it runs, a quiz of five questions and the usual problems.
- Teaching choices: a summary in three cards first, a cast so the
  reader follows people instead of commands, a diagram of where each
  thing lives (team.toml, the inventory, the item branches, the pull
  requests), one chapter per moment with what the person says, the
  command behind it, what they see and a line of what changes in the
  repository; the reasons behind a rule are folded under "why" so the
  page stays short to read.
- The terminal lines are the kit's own messages: `member add`, `join`,
  `team.py claim` (its three refusals), `away` and the state lines were
  run on a scratch project made with `install.sh new` and two clones on
  a local remote. The Agreement and status lines that need a forge are
  written from `agreement.py` and `status.py`.
- New styles in `site/style.css`: the cast, the chapter map, `.diagram`
  with `.flow` (boxes and arrows that build up, and a refused box that
  shakes) and `.board`, `.repo-change`, `.why`, `.pitfall`, and `.docs`
  for the landing page. With reduced motion or no script, every diagram
  is shown whole.
- Links: the guides get a menu entry and a card for the team manual; the
  install manual's menu entry "Team" now opens the team manual; the
  "A team" sections of INSTALL.md and INSTALACAO.md end with a link to
  it. On the landing page the menu entry "Guides" became "Manuals",
  which goes to the new band, and the hero has a "Manuals" button.
- `tools/test-kit.sh` checks the links and anchors of the two new pages
  with the others.
