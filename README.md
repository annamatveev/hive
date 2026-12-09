<p align="center"><img src="logo.svg" width="72" height="72" alt="Hive logo"></p>

<h1 align="center">Hive</h1>

<p align="center"><b>One task board for you and Claude, across all your projects.</b></p>

When you work on several projects with Claude Code, each one keeps its own `TASKS.md`, and the
to-dos get scattered across folders and sessions. It's hard to see what's due, what's waiting on
you, and what Claude is handling.

Hive puts every project's `TASKS.md` on one live board. Claude writes and updates the tasks as it
works; you see them all in one place, drag them between columns, and jump into the right project
with one click. It runs on your own computer and reads plain files, so nothing leaves your machine.

<p align="center"><a href="https://annamatveev.github.io/hive/"><b>Website and live demo</b></a></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/hive-demo-dark.gif">
  <img src="docs/hive-demo-light.gif" alt="Hive board demo: adding a task, dragging a card to In progress, showing only Claude's tasks, and searching every task">
</picture>

<sub>Demo data: add a task, drag it to In progress, filter by who, search. Light and dark follow your system. <a href="https://annamatveev.github.io/hive/#demo">Try it in your browser.</a></sub>

- Finds every `TASKS.md` one or two folders inside your home folder by itself. ⚙ Settings lets you untick
  files, add any TASKS.md it missed, and change where and how deep it looks. The first open shows what it found.
- Columns by status, date or project, with optional swimlanes per project. Collapse a project row with ▾;
  collapsed rows, filters and views stay as you left them after a refresh.
- Drag a card to move the task in its `TASKS.md`, or click ✓ to resolve it. ⌘Z / Ctrl+Z undoes it.
- Quick add, a Today strip, ⚡ quick tasks, stale flags, and one click into the project in Claude.
- See what Claude is working on right now: In progress cards pulse, with a link to the conversation.
- ⌘K search across every task, a "Done this week" view, and keyboard shortcuts (J/K, E, D, O, press ? for all).
- The Today strip starts with **Start with**: the one task to do now, and why (N jumps to it).
- Checklists under a task show progress on the card (Claude ticks parts as they're done); `blocked by:` dims a
  task until the other one is done. Claude resolves tasks that turn out to be done already.
- A warning shows any line Hive can't read (`/hive check` explains it), so nothing silently disappears.
- **Export** downloads the board as a Markdown report (`/hive report` in chat).
- Pause notes: when Claude stops mid-task it leaves a one-line note (done, decided, left); the card shows ⏸ and
  the next session picks up from there.
- Old finished tasks move to `TASKS-done.md` instead of being deleted; ⌘K and the "All done" view search them.
- **Live work shows up by itself:** a Claude session working in a project shows in In progress right away,
  labeled with your first message: "Claude is working", then "Your turn" when its reply asks you something (also on the Today strip),
  then Done when the session closes or after a quiet day (Open jumps into project threads, Resume reopens ended
  sessions in Terminal). When it starts real work it puts its own card there
  (marked `#live`) and keeps its open steps as a checklist. If the session goes quiet for 6 hours with steps
  left, Hive turns the card into a "Complete: …" to-do, so nothing is forgotten. A small plugin hook records
  only when each folder's session was last active.
- **Files stay small:** done tasks move to `TASKS-done.md` after a week, at most 3 "Complete: …" leftovers
  stay per project (older ones fold into one "Leftovers" card), and a 🧹 tidy bar flags duplicate or
  long-stuck cards with one-click fixes (`/hive check` lists them too).
- Drop a card into **In progress** and Hive offers to start work: your tasks open a Claude session with the
  task typed in, ready to send. Claude's own tasks can run **in the background** (opt-in: put
  `{"backgroundRuns": true}` in `~/.hive/settings.json`). Hive asks each time, Claude may read and edit files in
  that project but not run commands, and the card shows the result with a `claude --resume` link.
- `/hive today` gives the same in chat: what to start with, then today's overview; `/hive demo` opens a sample board to try it safely.
- Refreshes by itself when any `TASKS.md` changes. Standard library Python only, listens on this
  computer only (127.0.0.1), no accounts, nothing leaves your computer.

## Install as a Claude Code plugin (recommended)

In Claude Code:

```
/plugin marketplace add annamatveev/hive
/plugin install hive@hive
```

Then run `/hive`. It starts the board (and sets it to start at login) and opens
http://localhost:8765. The plugin also adds the `tasks-md` skill, so every Claude session keeps your
`TASKS.md` files in the format the board reads, moves a task to In Progress when you start it,
links its conversation, and adds a dated to-do whenever it tells you to wait, check back or do a step later ("tomorrow's step is…",
"if it hasn't appeared by Thursday…"). Anything that can't or shouldn't start before its date (a review window,
a cooldown, scheduled work for a later day) goes in Waiting On as `from <date>`, and the board moves it back to Active on
that date, so Active only holds what you can work on now. A Stop hook catches replies where Claude forgot. When work is finished or replaced, Claude also closes the
matching to-dos, so stale ones don't pile up.

Needs Python 3 on macOS, Linux or Windows. Start-at-login uses a LaunchAgent on macOS (tested), a systemd
user service on Linux, and the Startup folder on Windows (Linux and Windows not tested yet; `/hive` starts
the board either way).

## New projects

`/hive add-project ab-studio` (or `--area side-hustles`) creates the folder with TASKS.md and CLAUDE.md, puts it
on the board, and prints the line to paste into the new Claude project's instructions so its threads run on
your computer. Hive only sees Claude work that runs on your computer; a project thread in the cloud is invisible
unless it reports through the optional status repo below.

## Cloud threads (optional)

Threads that run in the cloud can't reach your computer's files. Give them one private GitHub repo to write a
small status file to (format: [hive-status README](https://github.com/annamatveev/hive-status) style:
`sessions/<project>/<thread>.json` with title, state, question and checklist), clone it to `~/.hive/status`,
and Hive pulls it every few minutes. Cloud threads then show on the board with a ☁ mark, including
"Your turn" with their question.

## Settings (optional)

Nothing is needed to start. To set names, colours and Claude project links, create
`~/.hive/projects.json` like [projects.example.json](projects.example.json):

- `owners`: who tasks belong to. Default: your computer account's first name, and Claude.
- `projects`: `[name, folder inside your home folder, colour, optional Claude project link]`.
  Folders you don't list still show up, named after the folder.

Hive keeps its undo history and small state files in `~/.hive` too.

## Without the plugin

```
git clone https://github.com/annamatveev/hive && cd hive
bash install.sh     # macOS / Linux: start now and at every login; bash uninstall.sh to stop
# Windows: powershell -ExecutionPolicy Bypass -File install.ps1   (uninstall.ps1 to stop)
```

Or just `python3 server.py`. Editing `server.py` restarts the server and reloads the page by itself.

## The TASKS.md format

```
## Active
- [ ] **Record the demo video** - Dana, due Dec 9
  - Details go on indented lines.
## In Progress
## Waiting On
## Someday
## Done
- [x] ~~Ship the logo~~ (2026-12-06)
```

Steps and blockers:

```
- [ ] **Write the "about us" page** - Dana + Claude, due Dec 11
  - [x] Collect three customer quotes
  - [ ] Add the team photo
- [ ] **Online gift cards** - Dana, blocked by: Domain transfer
```

MIT licensed.
