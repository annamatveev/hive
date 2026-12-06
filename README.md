# Tasks overview

One live page with every project's TASKS.md: http://localhost:8765

- Finds every TASKS.md one or two folders under your home folder by itself. `projects.json` (copy
  `projects.example.json`; it stays off git) sets names and colours. Standard library only, listens on 127.0.0.1 only, read only.
- The page reloads by itself within 2 seconds of any TASKS.md change, and after midnight.
- Editing `server.py` restarts the server and reloads the open page by itself. A save with a syntax error is skipped (see server.log).
- Drag a card to another column to move the task in its TASKS.md. Cmd+Z / Ctrl+Z undoes it.
- "Open in Claude" / "Work on it" opens a new Claude Code session in that project's folder (Claude desktop app).
- `bash install.sh` starts it now and at every login. `bash uninstall.sh` stops it.
- Without installing: `python3 server.py`, or a one-off file: `python3 server.py --build out.html`.
