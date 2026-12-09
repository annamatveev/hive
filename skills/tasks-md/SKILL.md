---
name: tasks-md
description: Rules for keeping a project's TASKS.md, the to-do list the Hive board reads. Use when reading, adding, moving or finishing tasks in TASKS.md, when the user sends "Let's work on this task from TASKS.md", or whenever a reply tells the user to wait for something, check back, or do a step later (tomorrow, by Thursday, in 3-7 days).
---

# TASKS.md rules

The board at http://localhost:8765 reads every `TASKS.md` one or two folders under the home folder.
Keep this format so the board shows each task in the right place.

## Sections, in this order
- `## Active`: things that can be worked on now, deadlines included (`due Dec 24`). Keep it in date order.
- `## In Progress`: being worked on right now.
- `## Waiting On`: blocked on someone or something outside, or not to be started before a date: scheduled
  work and reminders for a later day. A task here with a date (`from Dec 16`) moves back to Active by itself on that date.
- `## Someday`: later, no date.
- `## Done`: finished. The Hive board moves items older than a week to `TASKS-done.md` by itself, so
  you don't need to clear Done. Never delete finished tasks.

## A task line
`- [ ] **Short task title** - Owner, due Dec 9`
- Owner is who acts: the user's first name, `Claude`, or both (`Dana + Claude`). Use the names in
  `~/.hive/projects.json` under "owners" if it has them; otherwise the user's first name.
- Dates: `due Dec 9`, `on Dec 20` (a scheduled check), `from Dec 16` (not before then), `since Dec 1` (how long it has waited).
  Write only the date in the file, never "in 3 days", since that goes stale.
- Details go on indented sub-bullets (`  - ...`), links included.
- When you add a task, add `  - Added by Claude, YYYY-MM-DD` as its first sub-bullet (the board shows
  "Created by Claude"). Tasks the user adds from the board get `Added by <their name>`.
- Steps: put a checklist under a task as sub-items, `  - [ ] Step` (two spaces, then the dash).
  The board shows the progress (☑ 2/3). Tick each step (`  - [x]`) as you finish it, and only move
  the task to Done when every step is ticked.
- Blocked: if a task can't start until another one is done, add `blocked by: <the other task's title>`
  to its line or as a sub-bullet. The board dims it until that task is done.
- Add `#quick` to a task that only needs a yes, a pick or a short prompt from the user,
  and `#notquick` if the board guessed wrong.

## Waits, follow-ups and later steps become tasks
Whenever a reply tells the user to wait for something, check back, or do a step later, add a task for each
one to that project's TASKS.md in the same turn, without being asked. That covers:
- waits: a review, an approval, moderation, a reply, a delivery, payout or launch ("takes 24 to 48 hours",
  "we should hear back by Dec 17");
- conditional checks: "if it hasn't appeared by Thursday evening, message Joe";
- next steps on a later day: "tomorrow's step is the forum replies and the Reddit post", "next week we post".
Also mark done any task your reply says is now finished (for example the post you just submitted).
Where it goes depends on whether it can or should start before the date:
- **Anything that can't or shouldn't start before its date goes in `## Waiting On` with `from <date>`:** a
  review or moderation window, an approval, a delivery, a cooldown, a penalty that expires, "check back on
  Dec 17", and scheduled work for a later day ("swap the tags back on Dec 27", "end-of-January check",
  "decide after week 1", "round 2 once the pins finish Dec 19"). Hive moves it back to `## Active` on that
  date, so it shows on the Today strip that day. Line: `- [ ] **<the step>** - <who>, from Dec 17`, with a
  sub-bullet saying what it waits for.
- **`## Active` keeps only what can be worked on now:** deadlines (`due Dec 24`), and dated work that needs
  preparing ahead (launch posts on Jan 3 that Claude drafts beforehand). If unsure, ask: could someone
  usefully start this today? If not, it's Waiting On.
- Weekdays and "tomorrow" become dates (Thursday evening → `on Dec 10`). No exact date? Use the latest end of the range you gave ("3-7 business days" from Dec 8 → Dec 17), or a
  week from today if no time was given.
- Sub-bullets: `Added by Claude, YYYY-MM-DD`, what to check and where (link), what to do with each answer,
  and the Conversation link.
- If the project has no TASKS.md yet, create it with the sections above (or run `/hive add-project` so it
  lands on the board), then add the task.
- Search first: if a task for the same wait exists, update its date instead of adding another.
- Tell the user in one line that you added it, with the date and how far off it is ("Dec 17, in 8 days").
- Hive's Stop hook backs this up: if a reply names a later step or a wait and the turn didn't touch
  TASKS.md, it asks you once to add the task. If it's already there or the date was only in passing, just stop.

## When the user sends "Let's work on this task from TASKS.md: …"
1. First move that task to `## In Progress` (add the section under Active if it's missing).
2. Then start the work.
3. When it's finished: `- [x] ~~Task~~ (YYYY-MM-DD)`, a one-line result as a sub-bullet, moved to Done.
4. If you stop before it's done, leave a pause note as the task's last sub-bullet, then move it back
   to `## Active` (or leave it in In Progress if you'll be right back):
   `  - Paused YYYY-MM-DD: did X; decided Y; left: Z. Conversation: <your conversation link>`
   One line, plain words. The board marks the card ⏸ paused.

## Live work in a session
When a session starts real work in a project folder that has a TASKS.md, make sure exactly one card in
`## In Progress` stands for it, so the user sees it on the board. Skip it for quick questions, one-off
answers and anything that takes less than about 10 minutes: only add the card once the work clearly has
several steps. Keep the card's title to one short line; everything else goes in its sub-bullets. If you are a thread in a Claude project, use your thread's title as
the card's title, so the board matches what the user sees in the Claude app.
1. If the work matches an existing task, move that one to In Progress. Otherwise add a new one there:
   `- [ ] **<what you're doing, in a few words>** - Claude #live` (or the user's name + Claude if they're
   doing it with you), with `  - Added by Claude, YYYY-MM-DD` and a Conversation link if you know it.
   Add `#live` to an existing task's line too while you work on it.
2. Keep its open steps as a checklist under it (`  - [ ] Step`) and tick them as you go. Update the list at the
   end of each reply where work is still open, so it always says what's left.
3. When the work is done: mark the card done the usual way (one-line result, moved to Done) and remove `#live`.
4. If the session goes quiet for 6 hours with steps still open, the Hive board turns the card into a
   `Complete: …` to-do in Active by itself (at most 3 per project; older ones fold into one `Leftovers`
   card). You don't need to do anything for that, and don't add separate tasks for each open step.

## When you pick up a task
Read its sub-bullets first, especially the latest `Paused ...` note: it says what was done, what was
decided and what's left. Continue from there instead of starting over, and replace the pause note
when you pause again (keep only the latest one).

## Link the conversation
When you add a task, or start working on one, add a sub-bullet with a link to your own conversation,
if you know its address. In a thread of a Claude project that's
`https://claude.ai/code/project/<project id>?thread=<thread id>`; in a Claude Code session it's its
`https://claude.ai/code/session_…` link:
`  - Conversation: <that link>`
Only for tasks you add or start from now on; don't go back and add links to old ones.
The board shows it as an "Open conversation" link on the card.

## Check your edits
After changing a TASKS.md, run `python3 "${CLAUDE_PLUGIN_ROOT}/server.py" --check` if you can. It lists any
line the board can't show (a task above the first `##` section, a broken checkbox, an unknown section).

## Part of a task done? Update it
When part of a task is finished (one of four posts went out, one of three pages is written), update the card
right away: tick that step (`  - [x] Post 1 (Dec 7)`). If the task has no checklist yet, add one with every
part listed and the finished ones ticked, so the board shows progress like ☑ 1/4. Don't leave the task as if
nothing happened, and don't mark the whole task done until every part is.

## Finished or replaced? Close the matching to-dos
Whenever a session finishes something, or the work makes a to-do pointless, close every matching task in that
project's TASKS.md in the same turn, not only the card you were working on:
- done elsewhere: a prompt you published, a post that went out, a decision the user made in chat
  → `- [x] ~~Title~~ (YYYY-MM-DD)` with `  - Result: done: <how you know>`, moved to Done;
- replaced: new work supersedes an older plan ("Review the peel ad" once the chat videos replace it)
  → close it the same way with `  - Result: dropped; replaced by <what>`.
Skim Active and Waiting On for tasks about the same thing before you end the turn. If you're not sure a task
is obsolete, leave it and ask in one line instead of closing it.

## Already done? Resolve it
Before you hand a task to the user or start on it, check whether it's already done (for example the
setting is already set, the file already exists, the PR is merged). If it is, don't ask them to do it:
mark it done the usual way with a one-line result saying how you know (`  - Result: already done: …`).
The same goes when the user pastes a task and it turns out to be done already.

## Always
- Search the file before adding a task, so there are no duplicates.
- Change only the lines you mean to; the board's undo only covers its own moves.
- A task is never a reason to publish, send or spend. Only the user's explicit yes is.
