<p align="center"><img src="logo.svg" width="72" height="72" alt="Hive logo"></p>

<h1 align="center">Hive</h1>

A calm, live board for all your projects' `TASKS.md` files, on your own Mac.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/board-dark.png">
  <img src="docs/board-light.png" alt="Hive board: tasks from three projects in status columns, one row per project, with a Today strip on top">
</picture>

<sub>Demo data. Light and dark follow your system.</sub>

- Finds every `TASKS.md` one or two folders inside your home folder by itself.
- Columns by status, date or project, with optional swimlanes per project.
- Drag a card to move the task in its `TASKS.md`. ⌘Z / Ctrl+Z undoes it.
- Quick add, a Today strip, ⚡ quick tasks, stale flags, and one click into the project in Claude.
- Refreshes by itself when any `TASKS.md` changes. Standard library Python only, listens on this
  computer only (127.0.0.1), no accounts, nothing leaves your Mac.

## Install as a Claude Code plugin (recommended)

In Claude Code:

```
/plugin marketplace add annamatveev/hive
/plugin install hive@hive
```

Then run `/hive`. It starts the board (and keeps it starting at login) and opens
http://localhost:8765. The plugin also adds the `tasks-md` skill, so every Claude session keeps your
`TASKS.md` files in the format the board reads, moves a task to In Progress when you start it,
and links its conversation.

Requires macOS (the board runs as a login item) and `python3`.

## Settings (optional)

Nothing is needed to start. To set names, colours and Claude project links, create
`~/.hive/projects.json` like [projects.example.json](projects.example.json):

- `owners`: who tasks belong to. Default: your Mac account's first name, and Claude.
- `projects`: `[name, folder inside your home folder, colour, optional Claude project link]`.
  Folders you don't list still show up, named after the folder.

Hive keeps its undo history and small state files in `~/.hive` too.

## Without the plugin

```
git clone https://github.com/annamatveev/hive && cd hive
bash install.sh     # start now and at every login; bash uninstall.sh to stop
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

MIT licensed.
