# Tasks overview

One live page with every project's TASKS.md: http://localhost:8765

- `server.py` reads the folders listed in `projects.json` (copy `projects.example.json` to start;
  it stays off git). Standard library only, listens on 127.0.0.1 only, read only.
- The page reloads by itself within 2 seconds of any TASKS.md change, and after midnight.
- Editing `server.py` restarts the server and reloads the open page by itself. A save with a syntax error is skipped (see server.log).
- `bash install.sh` starts it now and at every login. `bash uninstall.sh` stops it.
- Without installing: `python3 server.py`, or a one-off file: `python3 server.py --build out.html`.
