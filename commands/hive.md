---
description: Open the Hive board (all projects' TASKS.md) and start it if it isn't running
---

1. Check whether the board answers: `curl -s -o /dev/null -w "%{http_code}" http://localhost:8765/version`
   (on Windows without curl: `powershell -c "(iwr http://localhost:8765/version -UseBasicParsing).StatusCode"`).
2. If it doesn't answer 200, start it now and at every login:
   - macOS or Linux: `bash "${CLAUDE_PLUGIN_ROOT}/install.sh"`
   - Windows: `powershell -ExecutionPolicy Bypass -File "${CLAUDE_PLUGIN_ROOT}/install.ps1"`
   If that fails, start it just for now with `python3 "${CLAUDE_PLUGIN_ROOT}/server.py"` in the background.
   It only listens on this computer. Tell the user in one line that you started it.
3. Open http://localhost:8765 for the user and say in one line what's due today or overdue in the
   current project's TASKS.md, if it has one.
