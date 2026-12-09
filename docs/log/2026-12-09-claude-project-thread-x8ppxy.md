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
  it. On the landing page the menu entry "Guides" became "Guides and
  manuals", which goes to the new band, and the hero's button "Guides
  step by step" became "Guides and manuals".
- Then Brahm asked for the same names everywhere, since a page was
  sometimes called a manual and sometimes a guide, and for a link back
  to the landing page in the menu of the manuals. The names are now:
  Guides (the illustrated page, site/guias/), Install manual
  (INSTALL.md and its page), Team manual (the new page), and "Guides
  and manuals" for the three. README, LEIA-ME, INSTALL.md, INSTALACAO.md
  and the site were changed to them; "the guide of a team" now points
  to the Team manual, and OTHER-MODELS.md is no longer called "the
  guide". OTHER-MODELS.md and OUTROS-MODELOS.md still linked to the
  original kit's guides and called them the landing page: they now
  link to the Co-op kit's guides. The records (HISTORY, the log, the
  inventory and plan) keep the words of their time. The menus of the
  guides and of both manuals start with "← Home", kept on a phone,
  where the rest of the menu is hidden.
- `tools/test-kit.sh` checks the links and anchors of the two new pages
  with the others.

### 2026-12-09: the team's dashboard in the team manual (#NN)

- Asked by Brahm: the team manual did not show how people use the
  dashboard to follow the project and to delegate or accept work; review
  the manual, add it where it fits, and publish.
- A new chapter 3, "Follow it on the dashboard", right after everyone
  joins, since from then on the dashboard is each person's first screen:
  the four views of a team (Today, Distribution, Scope and decisions,
  Cost and trust), the published dashboard (read-only, a sentence to
  copy for each action), the local one (`dashboard.py --serve`, with a
  token per run), the "Who is looking" filter and a table of what each
  button runs. The chapters after it moved one number up.
- The same step on the dashboard where the story needs it: the leader
  delegates with "Propose this distribution" in the Distribution view
  (dividing the phase), a member accepts with "Take it" in the "Without
  an owner" column or sees the leader's choice as "Next" (taking an
  item), "Give it back" frees an item, and the leader approves the
  proposal from "Your turn" (agreeing on a change). The holiday chapter
  says what the dashboard shows of someone away.
- The screens are drawn in HTML (`.shot` with new `.dash__*` parts) and
  use the labels, sentences and buttons of `scripts/dashboard.py` in
  both languages; the terminal line of `--serve` was run on the scratch
  project. The day card, the cheat sheet, the quiz and the menu point
  to the new chapter.
