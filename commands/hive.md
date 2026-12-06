---
description: Open the Hive board of all your projects' TASKS.md. "/hive today" gives a short digest; "/hive demo" opens a sample board.
argument-hint: "[today | demo]"
---

The user ran `/hive $ARGUMENTS`.

**If the argument is `today`:** run `python3 "${CLAUDE_PLUGIN_ROOT}/server.py" --today` (use `python` on
Windows if `python3` isn't found) and show its output as a short digest in chat: overdue, due today,
next 2 days, stuck tasks, quick ones, and what's in progress. Keep the user's wording of each task.
Add one line suggesting what to start with. Don't change any TASKS.md.

**If the argument is `demo`:** start `python3 "${CLAUDE_PLUGIN_ROOT}/server.py" --demo` in the
background. It writes sample projects to a temporary folder and serves them on
http://localhost:8766, without touching the user's files. Open that address and tell the user it's
sample data they can drag, edit and undo freely. Stop it when they say they're done.

**Otherwise:**
1. Check whether the board answers: `curl -s -o /dev/null -w "%{http_code}" http://localhost:8765/version`
   (on Windows without curl: `powershell -c "(iwr http://localhost:8765/version -UseBasicParsing).StatusCode"`).
2. If it doesn't answer 200, start it now and at every login:
   - macOS or Linux: `bash "${CLAUDE_PLUGIN_ROOT}/install.sh"`
   - Windows: `powershell -ExecutionPolicy Bypass -File "${CLAUDE_PLUGIN_ROOT}/install.ps1"`
   If that fails, start it just for now with `python3 "${CLAUDE_PLUGIN_ROOT}/server.py"` in the background.
   It only listens on this computer. Tell the user in one line that you started it.
3. Open http://localhost:8765 for the user and say in one line what's due today or overdue in the
   current project's TASKS.md, if it has one.
