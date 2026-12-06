# Hive

A calm, live board for all your projects' TASKS.md files, on your own Mac.

One live page with every project's TASKS.md: http://localhost:8765

- Finds every TASKS.md one or two folders under your home folder by itself. `projects.json` (copy
  `projects.example.json`; it stays off git) sets names and colours. Standard library only, listens on 127.0.0.1 only, read only.
- The page reloads by itself within 2 seconds of any TASKS.md change, and after midnight.
- Editing `server.py` restarts the server and reloads the open page by itself. A save with a syntax error is skipped (see server.log).
- Drag a card to another column to move the task in its TASKS.md. Cmd+Z / Ctrl+Z undoes it.
- "Open in Claude" / "Work on it" opens a new Claude Code session in that project's folder (Claude desktop app).
- `bash install.sh` starts it now and at every login. `bash uninstall.sh` stops it.
- Without installing: `python3 server.py`, or a one-off file: `python3 server.py --build out.html`.

## As a Claude Code plugin

This repo is also a plugin marketplace. In Claude Code:

```
/plugin marketplace add annamatveev/hive
/plugin install hive@hive
```

You get `/hive` (opens the board, starting it if needed) and the `tasks-md` skill, which teaches
every session the TASKS.md format, including moving a task to In Progress when you click "Work on it".
Owners are read as "Anna" and "Claude" for now.
