---
description: Append a signed entry to today's Captain's Log (the shared Quire day page) with the Quire MCP daily_append tool
argument-hint: <task summary> [result]
---

Append an entry to today's Captain's Log, `Journals/Captains Log/YYYY-MM-DD` in Quire. The day
page is **shared**: Cam, Barbossa and Duet all write to it, and there is no separate agent log
(decision on [[Projects/Swab Migration]], 2026-12-17). Agents sign their entries; History records
the token and run too. Uses the Quire MCP tools (whichever Quire server is connected; none: run
`/quire-setup`).

## Arguments

- `task` (required): one line saying what the work was. Link the page it touched:
  `Fix the ETag path ([[Repositories/quire-cli]])`.
- `result` (optional, default `done`): `done` | `in progress` | `blocked` | `awaiting <thing>`
  (e.g. `awaiting signature`).

The rest of the entry (what happened, what was found) is composed from the session.

## Entry format

`daily_append` adds a bullet to the day page's `## Captures` section, stamped with
`[time:: HH:MM]`. **An entry is one line**: the headline with its link and `[result:: …]`, then
the outcome in a sentence or two, then the signature ` -- @barbossa` (you write it; the tool
doesn't sign):

```markdown
* [time:: 14:05] Integrate the edge server features into `quire-cli` ([[Repositories/quire-cli]]) [result:: awaiting signature]: 3 commits on `feat/edge`, tests green; the ETag path only works with a strong ETag, which Cloudflare strips. -- @barbossa
* [ ] [time:: 14:05] Sign the 3 commits on `feat/edge` in `~/git_local/quire-cli`, then merge @cam #agent [author:: barbossa] [created:: 2026-11-18] [priority:: medium]
```

- Outcome first, then the surprise, then the evidence (commits, paths, counts). A longer
  write-up goes on the project page; link it from the entry.
- `result`, not `state`: `state` is a task field. Find entries by result with
  `grep('\[result:: blocked\]', prefix="Journals/Captains Log/")`.
- Follow-ups for Cam are separate `task=True` entries with an `@cam` mention, `#agent`, and the
  attribute set from [`task_patterns.md`](../skills/quire-workflow/references/task_patterns.md).
  **Don't sign a task**: Quire reads the signature as a mention, so the task would also land in
  the signer's inbox. Credit it with `[author:: barbossa]`.

## Steps

1. **Append** the entry, then any follow-up tasks, under one run:

   ```text
   begin_session("Log: <headline>")                                          → run
   daily_append("<headline> [result:: done]: <outcome> -- @barbossa", run=run)
   daily_append("Follow-up … @cam #agent [author:: barbossa] [created:: YYYY-MM-DD] [priority:: medium]", task=True, run=run)
   ```

   Missed a day? `date="YYYY-MM-DD"` (with `time="HH:MM"` for when it happened; `time=""` for no
   stamp). Future dates are refused.

2. **Check it landed:** the answer names the page written. A timeout means it may still land:
   `daily()` and look for the line before retrying (or it is logged twice).

3. **Surface the link:**

   ```text
   Logged to [[Journals/Captains Log/YYYY-MM-DD]].
   Open: https://quire.coder.cam/Journals/Captains%20Log/YYYY-MM-DD
   ```

## Reading the log

`daily()` reads today's page, `daily(date="YYYY-MM-DD")` another day, `daily(last=7)` lists the
last days. To search it: `grep('zotero', prefix="Journals/Captains Log/", ignore_case=True)`.

## Style

- Plain prose, not bullets inside the entry: the log is read later, by Cam.
- Be concrete: commit hashes, file paths, counts, what was verified live versus in tests.
- Name what's **left** as tasks with an owner, not as a vague "next steps" sentence.
- No day roll-up entries: that swab is retired (Duet answers "what happened yesterday").

## Without the MCP

`qr daily --sign barbossa "…"` (it appends the ` -- @barbossa` itself) and `qr daily --task "…"`;
`--yesterday` / `--on YYYY-MM-DD` for another day.

## See also

- [`task_patterns.md`](../skills/quire-workflow/references/task_patterns.md): task anatomy and the hand-off patterns
- [`/quire-inbox`](quire-inbox.md): the other half of a hand-off
