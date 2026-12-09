### 2026-12-09: the landing page, README and LEIA-ME aligned (#76)

- Asked by Brahm with a screenshot: the title of the landing page broke
  at the hyphen of "Co-op". The title now sizes with its column (container
  units), so "Project Kit Co-op" holds one line from 320 to 1920 pixels
  wide, and "Co-op" never breaks even where those units are missing. The
  name in the menu and the footer keeps one line too.
- "Who it is for" in README and LEIA-ME was rewritten from the section
  of the landing page: its goal and its four cards, in its order. The
  Claude plans and the other plans, two rows before, are now the one row
  "On the plan you already have", as on the page.
- Reviewed for agreement: README gained the page's note that records
  never conflict at the merge and the move with `coop-kit migrate`, and
  its first steps are the page's three; the page lists the three views
  of the dashboard by the names the dashboard uses; the package tables
  say the page is published from `main`, not at a release. LEIA-ME got
  the logo and tagline README has. The guides and the manual were read
  and needed no change.
- Left as it is: LEIA-ME keeps the order of sections it inherited from
  the original, unlike README's (docs/upstream.md). Reordering it is a
  rewrite of the page, not asked here.
