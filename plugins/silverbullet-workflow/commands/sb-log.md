---
description: Append a signed entry to today's Captain's Log (the shared Quire day page) with qr daily
argument-hint: <task summary> [result]
---

Append an entry to today's Captain's Log, `Journals/Captains Log/YYYY-MM-DD` in Quire. The day
page is **shared**: Cam, Barbossa and Duet all write to it, and there is no separate agent log
(decision on [[Projects/Swab Migration]], 2026-12-17). Agents sign their entries; the history
records the token too.

## Arguments

- `task` (required): one line saying what the work was. Link the page it touched:
  `Fix the ETag path ([[Repositories/sb-cli]])`.
- `result` (optional, default `done`): `done` | `in progress` | `blocked` | `awaiting <thing>`
  (e.g. `awaiting signature`).

The rest of the entry (what happened, what was found) is composed from the session.

## Entry format

`qr daily` appends a bullet to the day page's `## Captures` section, stamped with
`[time:: HH:MM]`, and `--sign barbossa` adds ` -- @barbossa`. **An entry is one line**: the CLI
refuses line breaks. So write the headline with its link and `[result:: …]`, then the outcome
in a sentence or two on the same line:

```markdown
* [time:: 14:05] Integrate the edge server features into `sb-cli` ([[Repositories/sb-cli]]) [result:: awaiting signature]: 3 commits on `feat/edge`, tests green; the ETag path only works with a strong ETag, which Cloudflare strips. -- @barbossa
* [ ] [time:: 14:05] Sign the 3 commits on `feat/edge` in `~/git_local/sb-cli`, then merge @cam #agent [author:: barbossa] [created:: 2026-11-18] [priority:: medium]
```

- Outcome first, then the surprise, then the evidence (commits, paths, counts). A longer
  write-up goes on the project page; link it from the entry.
- `result`, not `state`: `state` is a task field. Find entries by result with
  `qr grep '\[result:: blocked\]' "Journals/Captains Log/"`.
- Follow-ups for Cam are separate `--task` entries with an `@cam` mention, `#agent`, and the
  attribute set from [`task_patterns.md`](../skills/silverbullet-workflow/references/task_patterns.md).
  **Don't `--sign` a task**: Quire reads the signature as a mention, so the task would also land in
  the signer's inbox. Credit it with `[author:: barbossa]`.

## Steps

1. **Append** the entry, then any follow-up tasks:

   ```bash
   qr daily --sign barbossa "$HEADLINE [result:: done]: $OUTCOME"
   qr daily --task "Follow-up … @cam #agent [author:: barbossa] [created:: $(date +%F)] [priority:: medium]"
   ```

   Text that starts with `-` or contains a global option goes after `--`
   (`qr daily --sign barbossa -- "--dry-run was clean"`). Missed a day? `--yesterday`, or
   `--on YYYY-MM-DD` (with `--time HH:MM` for when it happened).

2. **Check it landed:** the JSON reply is `{"path", "conflict"}`. `conflict: true` means the server
   could not merge the append and wrote the bullet to a conflict copy at `path`: tell Cam, and
   don't retry blindly (that would log it twice).

3. **Surface the link:**

   ```text
   Logged to [[Journals/Captains Log/YYYY-MM-DD]].
   Open: https://quire.coder.cam/Journals/Captains%20Log/YYYY-MM-DD
   ```

## Reading the log

`qr daily` prints today's page, `qr daily --yesterday` or `--on YYYY-MM-DD` another day,
`qr daily -n 7` lists the last days. To search it: `qr grep -i 'zotero' "Journals/Captains Log/"`.

## Style

- Plain prose, not bullets inside the entry: the log is read later, by Cam.
- Be concrete: commit hashes, file paths, counts, what was verified live versus in tests.
- Name what's **left** as tasks with an owner, not as a vague "next steps" sentence.
- No day roll-up entries: that swab is retired (Duet answers "what happened yesterday").

## See also

- [`task_patterns.md`](../skills/silverbullet-workflow/references/task_patterns.md): task anatomy and the hand-off patterns
- [`/sb-inbox`](sb-inbox.md): the other half of a hand-off
