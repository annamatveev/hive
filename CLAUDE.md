# Working on Hive

- Hive is one file, `server.py` (Python standard library only, no dependencies). Ask before adding any.
- After editing the page's JavaScript, run `node --check` on the served script and load the page once:
  a JavaScript error blanks the whole board.
- Test file-changing features on `python3 server.py --demo` (sample data on :8766) or on copies, never on
  real TASKS.md files.

## Keep the website and README in step with the product
Whenever a feature is added, changed or removed, update in the same change:
- `docs/index.html`, the landing page at annamatveev.github.io/hive: the feature cards, the "how it works"
  steps, the demo board and any example text that shows the old behavior.
- `README.md`: the feature list and any example.
- `skills/tasks-md/SKILL.md` if Claude sessions need to know about it, and the plugin version in
  `.claude-plugin/plugin.json`.
If a screenshot or GIF in `docs/` now shows something that no longer exists, say so, or retake it from the
demo board.
