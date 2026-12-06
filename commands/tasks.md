---
description: Open the command center board (all projects' TASKS.md) and start it if it isn't running
---

1. Check whether the board answers: `curl -s -o /dev/null -w "%{http_code}" http://localhost:8765/version`.
2. If it doesn't answer 200, start it at login and now with `bash "${CLAUDE_PLUGIN_ROOT}/install.sh"`
   (it only listens on this computer). Tell the user in one line that you started it.
3. Open http://localhost:8765 for the user (`open` on macOS) and say in one line what's due today
   or overdue in the current project's TASKS.md, if it has one.
