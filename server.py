#!/usr/bin/env python3
"""All projects' TASKS.md files on one live page, served on this Mac only.

Run:    python3 server.py                 # http://localhost:8765 (127.0.0.1 only, read only)
Static: python3 server.py --build out.html
Standard library only. Every page load reads the TASKS.md files fresh; an open page checks
every 1.5 seconds and reloads when any file changes (TASKS.md or this server.py,
which also restarts the server by itself), and again after midnight so
"in X days" stays right.
"""
import datetime
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import pathlib
import re
import sys
import threading
import time

ROOT = pathlib.Path(os.environ.get("TASKS_ROOT", pathlib.Path.home()))
HERE = pathlib.Path(__file__).resolve().parent
# Your projects live in projects.json (kept off git); projects.example.json shows the shape.
# Each entry: [name, folder under ROOT, colour].
_CONFIG = HERE / "projects.json"
PROJECTS = [tuple(x) for x in json.loads(
    (_CONFIG if _CONFIG.exists() else HERE / "projects.example.json").read_text(encoding="utf-8"))]
MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
DATE_RE = re.compile(
    r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+(\d{1,2})(?:\s*-\s*(\d{1,2}))?",
    re.I,
)
TASK_RE = re.compile(r"^- \[( |x|X)\] (.*)$")
DUE_WORDS = {"due", "on", "from", "start", "starts", "by", "arrives", "until", "before", "after"}
OWNER_RE = re.compile(r"^(Anna|Claude)(?:\s*\+\s*(Anna|Claude))?", re.I)
URL_RE = re.compile(r"https?://\S+")
SELF = pathlib.Path(__file__).resolve()


def to_date(month, day, today):
    d = datetime.date(today.year, MONTHS.index(month[:3].lower()) + 1, int(day))
    if (today - d).days > 180:  # "Jan 5" written in December means next year
        d = d.replace(year=d.year + 1)
    return d


def parse_dates(rest, today):
    """Return (due, end, since) as ISO strings or None."""
    due = end = since = None
    for m in DATE_RE.finditer(rest):
        words = re.findall(r"[a-z]+", rest[: m.start()].lower())[-2:]
        d = to_date(m.group(1), m.group(2), today)
        e = to_date(m.group(1), m.group(3), today) if m.group(3) else None
        if words and words[-1] == "since":
            since = since or d.isoformat()
        elif due is None and DUE_WORDS & set(words):
            due, end = d.isoformat(), (e.isoformat() if e else None)
    return due, end, since


def parse_owner(rest):
    m = OWNER_RE.match(rest.strip())
    if not m:
        return ""
    names = [n.capitalize() for n in m.groups() if n]
    return " + ".join(names)


def parse_file(name, colour, path, today):
    tasks, section, current = [], "", None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if line.startswith("## "):
            section, current = line[3:].strip(), None
            continue
        m = TASK_RE.match(line)
        if m:
            done = m.group(1).lower() == "x" or section.lower() == "done"
            body = m.group(2).strip()
            t = re.match(r"^\*\*(.+?)\*\*\s*(?:-\s*)?(.*)$", body) or re.match(r"^~~(.+?)~~\s*(?:-\s*)?(.*)$", body)
            title, rest = (t.group(1), t.group(2)) if t else (body, "")
            title = re.sub(r"\s*\(\d{4}-\d{2}-\d{2}\)\s*$", "", title.replace("~~", "").replace("**", ""))
            due, end, since = parse_dates(rest, today) if not done else (None, None, None)
            current = {
                "project": name, "colour": colour, "section": section, "done": done,
                "title": title.strip(), "rest": rest.strip(), "owner": parse_owner(rest),
                "due": due, "end": end, "since": since, "notes": [], "links": [],
                "doneOn": (re.search(r"\d{4}-\d{2}-\d{2}", body) or [None])[0] if done else None,
            }
            tasks.append(current)
            continue
        if current and line.startswith("  - "):
            note = line[4:].strip()
            for url in URL_RE.findall(note):
                current["links"].append(url.rstrip(").,"))
            note = URL_RE.sub("", note).replace("Details:", "").strip(" .:")
            if note:
                current["notes"].append(note)
    return tasks


def files():
    return [(name, colour, ROOT / folder / "TASKS.md") for name, folder, colour in PROJECTS]


def version():
    h = hashlib.sha1()
    for _, _, p in files():
        h.update(f"{p}:{p.stat().st_mtime_ns if p.exists() else 0};".encode())
    h.update(datetime.date.today().isoformat().encode())
    h.update(f"{SELF.stat().st_mtime_ns};".encode())  # code edits also reload the page
    h.update(f"{_CONFIG.stat().st_mtime_ns if _CONFIG.exists() else 0};".encode())
    return h.hexdigest()[:12]


def render():
    today = datetime.date.today()
    tasks, missing = [], []
    for name, colour, p in files():
        if p.exists():
            try:
                tasks += parse_file(name, colour, p, today)
            except Exception as e:  # one broken file shouldn't hide the others
                missing.append(f"{name} (couldn't read: {e})")
        else:
            missing.append(name)
    shown = {t["project"] for t in tasks}
    data = {
        "built": datetime.datetime.now().strftime("%H:%M"),
        "version": version(),
        "projects": [{"name": n, "colour": c} for n, f, c in PROJECTS if (ROOT / f / "TASKS.md").exists()],
        "missing": missing,
        "tasks": tasks,
    }
    return TEMPLATE.replace("/*DATA*/null", json.dumps(data, ensure_ascii=False))


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):
            body, kind = render().encode(), "text/html; charset=utf-8"
        elif path == "/version":
            body, kind = version().encode(), "text/plain"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def restart_on_edit():
    """Dev reload: when server.py or projects.json is saved, start again with the new code.
    A file with a syntax error is skipped, so the old code keeps serving until it's fixed."""
    def stamp():  # projects.json is read at start, so editing it restarts too
        return (SELF.stat().st_mtime_ns, _CONFIG.stat().st_mtime_ns if _CONFIG.exists() else 0)
    seen = stamp()
    while True:
        time.sleep(0.5)
        try:
            now = stamp()
            if now == seen:
                continue
            seen = now
            compile(SELF.read_text(encoding="utf-8"), str(SELF), "exec")
        except SyntaxError as e:
            print(f"server.py has an error, still running the old code: {e}", flush=True)
            continue
        except OSError:
            continue  # mid-save; try again next tick
        print("server.py changed, restarting", flush=True)
        os.execv(sys.executable, [sys.executable, str(SELF), *sys.argv[1:]])


def main():
    if len(sys.argv) > 2 and sys.argv[1] == "--build":
        out = pathlib.Path(sys.argv[2])
        out.write_text(render(), encoding="utf-8")
        print(f"wrote {out}")
        return
    port = int(os.environ.get("TASKS_PORT", "8765"))
    print(f"Tasks overview on http://localhost:{port}", flush=True)
    threading.Thread(target=restart_on_edit, daemon=True).start()
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>All projects: to-do</title>
<style>
  :root { --bg:#f6f3ee; --card:#fffdf9; --ink:#2b2420; --soft:#7a6f66; --line:#e7dfd4; --warn:#b3261e; --ok:#3f8f5a; }
  @media (prefers-color-scheme: dark) {
    :root { --bg:#1b1917; --card:#252220; --ink:#efe9e2; --soft:#a79c92; --line:#36312d; --warn:#ff8a80; --ok:#8fd19e; }
  }
  * { box-sizing: border-box; }
  body { margin:0; background:var(--bg); color:var(--ink); font:15px/1.45 -apple-system, BlinkMacSystemFont, "Segoe UI", Rubik, sans-serif; }
  main { max-width: 860px; margin: 0 auto; padding: 20px 16px 60px; }
  header h1 { font-size: 22px; margin: 0 0 2px; letter-spacing: -0.01em; }
  header p { margin: 0; color: var(--soft); font-size: 13px; }
  .bar { display:flex; flex-wrap:wrap; gap:6px; margin: 16px 0 6px; }
  .chip { border:1px solid var(--line); background:var(--card); color:var(--ink); border-radius:999px; padding:5px 11px; font-size:13px; cursor:pointer; user-select:none; }
  .chip[aria-pressed="true"] { background: var(--ink); color: var(--bg); border-color: var(--ink); }
  .chip .dot { display:inline-block; width:8px; height:8px; border-radius:50%; margin-right:6px; vertical-align: 1px; }
  .stats { display:flex; gap:10px; margin: 14px 0 4px; flex-wrap: wrap; }
  .stat { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:8px 12px; min-width: 96px; }
  .stat b { display:block; font-size: 20px; }
  .stat span { color:var(--soft); font-size:12px; }
  .stat.warn b { color: var(--warn); }
  section { margin-top: 22px; }
  section h2 { font-size: 13px; text-transform: uppercase; letter-spacing: .06em; color: var(--soft); margin: 0 0 8px; }
  section h2 small { font-weight: normal; text-transform: none; letter-spacing: 0; }
  .task { background:var(--card); border:1px solid var(--line); border-left:4px solid var(--c); border-radius:10px; padding:10px 12px; margin-bottom:8px; }
  .row { display:flex; gap:8px; align-items: baseline; flex-wrap: wrap; }
  .title { font-weight: 600; flex: 1 1 260px; }
  .done .title { text-decoration: line-through; color: var(--soft); font-weight: 500; }
  .meta { display:flex; gap:6px; flex-wrap: wrap; margin-top: 4px; font-size: 12.5px; color: var(--soft); }
  .pill { border-radius: 6px; padding: 1px 7px; background: var(--bg); border: 1px solid var(--line); white-space: nowrap; }
  .proj { color: var(--c); border-color: var(--c); }
  .when { color: var(--ink); }
  .over .when { color: var(--warn); font-weight: 600; }
  .today .when { color: var(--ok); font-weight: 600; }
  details { margin-top: 6px; font-size: 13px; color: var(--soft); }
  details ul { margin: 4px 0 0; padding-left: 18px; }
  details a { color: var(--soft); }
  .empty { color: var(--soft); font-size: 13px; padding: 4px 2px; }
  footer { margin-top: 30px; color: var(--soft); font-size: 12px; }
</style>
</head>
<body>
<main>
  <header>
    <h1>All projects: to-do</h1>
    <p id="sub"></p>
  </header>
  <div class="bar" id="owners"></div>
  <div class="bar" id="projects"></div>
  <div class="stats" id="stats"></div>
  <div id="groups"></div>
  <footer id="foot"></footer>
</main>
<script>
const DATA = /*DATA*/null;
const DAY = 86400000;
const today = new Date(); today.setHours(0,0,0,0);
const fmt = d => d.toLocaleDateString("en-US", { month: "short", day: "numeric" });
const parse = s => { const [y,m,d] = s.split("-").map(Number); return new Date(y, m-1, d); };
const diff = s => Math.round((parse(s) - today) / DAY);
function rel(n) {
  if (n === 0) return "today";
  if (n === 1) return "tomorrow";
  if (n === -1) return "yesterday, overdue";
  return n > 0 ? `in ${n} days` : `${-n} days ago, overdue`;
}
const state = { owner: "All", projects: new Set(DATA.projects.map(p => p.name)) };

function chip(label, pressed, onClick, colour) {
  const b = document.createElement("button");
  b.className = "chip"; b.setAttribute("aria-pressed", pressed);
  b.innerHTML = (colour ? `<span class="dot" style="background:${colour}"></span>` : "") + label;
  b.onclick = onClick; return b;
}
function renderBars() {
  const o = document.getElementById("owners"); o.innerHTML = "";
  ["All", "Anna", "Claude"].forEach(w => o.appendChild(chip(w === "All" ? "Everyone" : w, state.owner === w, () => { state.owner = w; render(); })));
  const p = document.getElementById("projects"); p.innerHTML = "";
  DATA.projects.forEach(pr => p.appendChild(chip(pr.name, state.projects.has(pr.name), () => {
    state.projects.has(pr.name) ? state.projects.delete(pr.name) : state.projects.add(pr.name); render();
  }, pr.colour)));
}
function card(t) {
  const el = document.createElement("div");
  const n = t.due ? diff(t.due) : null;
  el.className = "task" + (t.done ? " done" : "") + (n !== null && n < 0 && !t.done ? " over" : "") + (n === 0 && !t.done ? " today" : "");
  el.style.setProperty("--c", t.colour);
  let when = "";
  if (t.done && t.doneOn) when = `done ${fmt(parse(t.doneOn))}`;
  else if (t.due) when = `${fmt(parse(t.due))}${t.end ? "–" + fmt(parse(t.end)) : ""} · ${rel(n)}`;
  const since = t.since ? `<span class="pill">since ${fmt(parse(t.since))} (${-diff(t.since)} days)</span>` : "";
  const ownerPill = t.owner ? `<span class="pill">${t.owner}</span>` : "";
  const extra = t.rest.replace(/^(Anna|Claude)(\s*\+\s*(Anna|Claude))?\b[,;:]?\s*/i, "");
  const notes = (t.notes.length || t.links.length) ? `<details><summary>details</summary><ul>${
    t.notes.map(x => `<li>${esc(x)}</li>`).join("")}${t.links.map(u => `<li><a href="${u}" target="_blank" rel="noopener">${u.includes("notion") ? "old Notion page" : esc(u)}</a></li>`).join("")}</ul></details>` : "";
  el.innerHTML = `<div class="row"><span class="title">${esc(t.title)}</span></div>
    <div class="meta"><span class="pill proj">${t.project}</span>${ownerPill}${when ? `<span class="pill when">${when}</span>` : ""}${since}${
      extra && !t.done ? `<span>${esc(extra)}</span>` : ""}</div>${notes}`;
  return el;
}
function esc(s) { return s.replace(/[&<>"]/g, c => ({ "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;" }[c])); }
function render() {
  renderBars();
  const vis = DATA.tasks.filter(t => state.projects.has(t.project) && (state.owner === "All" || t.owner.includes(state.owner)));
  const open = vis.filter(t => !t.done);
  const active = open.filter(t => t.section === "Active");
  const groups = [
    ["Overdue", active.filter(t => t.due && diff(t.due) < 0)],
    ["Today", active.filter(t => t.due && diff(t.due) === 0)],
    ["Next 7 days", active.filter(t => t.due && diff(t.due) > 0 && diff(t.due) <= 7)],
    ["Later", active.filter(t => t.due && diff(t.due) > 7)],
    ["No date", active.filter(t => !t.due)],
    ["Waiting on", open.filter(t => t.section === "Waiting On")],
    ["Someday", open.filter(t => t.section === "Someday")],
    ["Done (last 7 days)", vis.filter(t => t.done && (!t.doneOn || diff(t.doneOn) >= -7))],
  ];
  groups.forEach(g => g[1].sort((a, b) => (a.due || "9999").localeCompare(b.due || "9999")));
  const s = document.getElementById("stats");
  const count = name => groups.find(g => g[0] === name)[1].length;
  s.innerHTML = `<div class="stat ${count("Overdue") ? "warn" : ""}"><b>${count("Overdue")}</b><span>overdue</span></div>
    <div class="stat"><b>${count("Today")}</b><span>today</span></div>
    <div class="stat"><b>${count("Next 7 days")}</b><span>next 7 days</span></div>
    <div class="stat"><b>${open.length}</b><span>open in total</span></div>`;
  const box = document.getElementById("groups"); box.innerHTML = "";
  groups.forEach(([name, list]) => {
    if (!list.length && !["Overdue", "Today"].includes(name)) return;
    const sec = document.createElement("section");
    sec.innerHTML = `<h2>${name} <small>${list.length}</small></h2>`;
    if (!list.length) sec.innerHTML += `<div class="empty">Nothing ${name.toLowerCase()}.</div>`;
    list.forEach(t => sec.appendChild(card(t)));
    box.appendChild(sec);
  });
}
document.getElementById("sub").textContent =
  `${today.toLocaleDateString("en-US", { weekday: "long", month: "long", day: "numeric" })} · live from TASKS.md · updated ${DATA.built}`;
document.getElementById("foot").textContent = DATA.missing.length ? `No TASKS.md yet: ${DATA.missing.join(", ")}.` : "";
render();
setInterval(async () => {
  try {
    const r = await fetch("/version", { cache: "no-store" });
    if (r.ok && (await r.text()) !== DATA.version) location.reload();
  } catch (e) { /* opened as a file, or the server is off */ }
}, 1500);
const midnight = new Date(today.getTime() + DAY);
setTimeout(() => location.reload(), midnight - new Date() + 2000);
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
