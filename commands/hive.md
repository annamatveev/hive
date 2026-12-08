---
description: Open the Hive board of all your projects' TASKS.md. Also "/hive today", "/hive add-project <name>", "/hive check", "/hive report" and "/hive demo".
argument-hint: "[today | add-project <name> | check | report | demo]"
---

The user ran `/hive $ARGUMENTS`.

**If the argument is `today` (or `next`):** run `python3 "${CLAUDE_PLUGIN_ROOT}/server.py" --today` (use `python` on
Windows if `python3` isn't found) and show its output as a short digest in chat: overdue, due today,
next 2 days, stuck tasks, quick ones, and what's in progress. It starts with "Start with": lead
with that pick and its reason, then the rest. Keep the user's wording of each task. Offer to start the
first one (if they say yes, follow the tasks-md skill: move it to In Progress first). Don't change any TASKS.md otherwise.

**If the argument starts with `add-project`:** a new project, so its work shows on the board. Ask in one line
for anything missing: its name, and (if `~/projects/<area>/` folders exist) which area (`home`, `personal`,
`side-hustles`). Then run `python3 "${CLAUDE_PLUGIN_ROOT}/server.py" --add-project <name> --area <area>`
(add `--title "Nice Name"` for a display name, or `--dir <path>` for a folder elsewhere). Show its output as is:
it includes the line to paste into the new Claude project's instructions and the Settings → Code step.

**If the argument is `check`:** run `python3 "${CLAUDE_PLUGIN_ROOT}/server.py" --check` and explain each
problem line in plain words, with the fix. Only fix a file if the user says so.

**If the argument is `report`:** run `python3 "${CLAUDE_PLUGIN_ROOT}/server.py" --report`, save the output
as `hive-report-<YYYY-MM-DD>.md` in the current folder, and show a three-line summary.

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
