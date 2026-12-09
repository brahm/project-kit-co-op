### 2026-12-09: an installation a beginner can follow (S-084, D-057, #70)

- The owner left the pilot (S-036) and the run on real GitLab and Gitea
  (S-056, B-052, B-053) to the community after 1.0.0, and asked that the
  installation be simple enough for a beginner following a tutorial
  (D-057). S-036 and S-056 leave the scope and keep their rows; B-052
  and B-053 are dropped by the decision.
- A walk through the installation from a clean computer (an empty home,
  a Portuguese system, no `gh` sign-in), by the terminal and by the
  agent's prompt, found what got in the way:
  - `coop-kit` was not on the PATH, so step 2 of the landing page
    (`coop-kit new`) failed with "command not found". The installer
    now adds `~/.local/bin` to the PATH in the file a new terminal reads,
    once.
  - In the home folder, where a terminal opens, the installer stopped
    with "only you can say". It now asks the name of a new project and
    makes it there.
  - A Portuguese computer got reports and a dashboard in English and
    the time zone UTC. The system's language and time zone now answer
    those two questions; an agent's explicit values still win.
  - The questions of `init-project.sh` used words such as "SPDX" and
    "repository service"; they are plainer.
  - The landing page's steps mixed the agent's prompt with a second
    `coop-kit new`; they are now prepare, install and create, talk.
    The guides install Homebrew on a Mac, which they assumed, and say
    that the agent asks before each command.
- The agent's path (the prompt in Claude Code) worked as it was.
- The manuals and `docs/parity.md` say GitLab and Gitea were checked on
  stand-ins only, and ask for reports in the issues.
- Left undone: the installer still speaks English at the terminal; a
  beginner in Portuguese is better served by the agent's prompt, which
  speaks their language, and the guides lead with it.
