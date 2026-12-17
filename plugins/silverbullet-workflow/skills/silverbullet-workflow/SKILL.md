---
name: silverbullet-workflow
description: |
  Cam's conventions for doing things in his notes, which now live in Quire (quire.coder.cam,
  formerly SilverBullet), with the `qr` CLI: starting a new project doc from the Project template,
  pulling, filing, or handing off tasks (owned by an `@cam` / `@barbossa` mention), appending to
  today's Captain's Log (the shared day page, signed), checking what's waiting (`qr inbox`, the old
  `sb inbox` / Mention Inbox), crediting authorship with `--sign`, writing as Barbossa, a 409 or a
  Library/ proposal on a write, and first-time `qr` setup on a fresh machine. Use it for "new
  project for X", "what's on my plate", "Barbossa's backlog", "log this", "Captain's Log", "anything
  for me", "hand this back to Cam", swabs, or "sb inbox". For how qr works, searching notes, queries,
  or the space layout, use the silverbullet skill instead. Not for plugin development or
  browser-side work.
---

# Quire workflow (formerly SilverBullet workflow)

The `silverbullet` skill says how `qr` works. This one holds Cam's conventions for the jobs below.
It needs `qr` on PATH and logged in; if `qr server ping` fails, run `/sb-setup`. SilverBullet is
read-only now: never write to it with `sb`.

Last verified against: claude-opus-5-5, qr 0.1.0, 2026-12-17.

## Identity: agent writes are Barbossa's, signed

Barbossa is the name of Cam's agent; `claude-code` is only the harness and does not belong on new
work. The `qr` default profile carries **Cam's token**, so history records an interactive write as
`token:Cam` and nothing in the text says an agent wrote it. So credit agent writes in the text:
`qr daily "…" --sign barbossa` on log entries, `[author:: barbossa]` on tasks. (Duet signs
`-- @duet`; Barbossa's own scheduled runs use their own token.)

## Jobs

### New project

Start from `Library/Templates/Project` rather than a blank page (`/sb-new-project` scaffolds it:
`qr page create "Projects/<Name>" --template Project`). The template is a starting place, not
handcuffs: adapt sections, and leave ones that don't apply empty. "Intermediate Packets" in
particular stays empty unless there is reusable output with value outside the project. Details:
[`references/project_template.md`](references/project_template.md).

### Tasks

Ownership is an `@name` mention (`@cam`, `@barbossa`) placed after the task text and before the
`#tags` and `[attributes]`; that is what reaches `qr inbox`. Attributes use a **double colon**:
`[priority:: high]`. `[assignee:: x]` (`[assignee: x]` in SilverBullet) is legacy: still read on
older tasks, never written. A work item carries an inline channel tag (`#agent`, `#shared`,
`#review`); an untagged checkbox is a plan step. Quire indexes every checkbox, so a mention on an
untagged one still lands in the inbox: never put a mention on a plan step.

```bash
qr inbox --to cam                       # open tasks that @mention cam
```

The canonical open-task query (mention or legacy assignee, tagged, open, outside `Library/`) is SQL
in [`references/task_patterns.md`](references/task_patterns.md#the-correct-query); `/sb-tasks` and
`/sb-inbox` run it. A task implies action and an owner. Considerations, observations, and "look
into this" items stay as bullets.

### Captain's Log

One page per day at `Journals/Captains Log/YYYY-MM-DD`, **shared by Cam and every agent**: there is
no separate agent log. `qr daily "…" --sign barbossa` appends a timestamped bullet to today's
`## Captures`; `qr daily` prints today's page, `qr daily -n 7` lists the last days. An entry is
**one line**: the work with a link to the page it touched, a `[result:: …]` attribute, then the
outcome in a sentence or two. A longer write-up belongs on the project page, linked from the entry.
Work left for Cam is a separate `qr daily --task` entry with an `@cam` mention and **no**
`--sign` (a signature on a task line is a mention too). `/sb-log` has the format. The day roll-up
is retired (Duet answers "what happened yesterday" on request).

### Hand-offs

- **Picking up:** `/sb-inbox` shows the open tasks waiting on someone. Worth running at the start of
  a session.
- **Handing back:** end with a task Cam can act on cold: what, where, and how (repo, branch, the
  exact command). `- [ ] … @cam #agent [author:: barbossa] [created:: YYYY-MM-DD] [priority:: …]`
- **Crediting vs addressing:** `--sign barbossa` credits the author; an `@mention` in a task asks
  someone to act. Sign log entries, never task lines.
- **Commits you can't sign:** commit on a feature branch, never `main`, and file the signing task.
  See [`references/task_patterns.md`](references/task_patterns.md#the-unsigned-commit-handoff).

### Writes that don't land

- **Exit 5 on `qr page edit` / `qr page write --base`:** the page changed since you read it (409).
  Nothing was written. Re-read, redo the edit on the new text, and never drop what someone else
  wrote in between. `qr page append` and `qr daily` merge by themselves and don't hit this.
- **Exit 7:** a write under `Library/` became a proposal. Not an error: tell Cam a proposal is
  waiting for him to apply on the code page.
- **Bulk edits:** `qr export PREFIX DIR`, edit, `qr push DIR --dry-run`, then `qr push DIR`. A push
  is one run that History can revert in one step; a conflict keeps the server's text and leaves a
  conflict copy.

## Cam's collaboration rules

- **Report-only first for destructive ops.** Bulk deletes, mass edits, anything irreversible:
  propose the plan, wait for explicit approval, then execute.
- **Verify before relaying** a sub-agent's claim; check the diff or output.
- **Captain framing.** Cam addresses agents as Captain and is addressed as same; light pirate
  vocabulary is welcome but not overdone.

## References

- [`references/task_patterns.md`](references/task_patterns.md): task anatomy, the canonical query, hand-off patterns
- [`references/project_template.md`](references/project_template.md): what the Project template has, what to fill

## Maintaining this skill

Taste (the rules above, the template stance, tasks vs bullets) is durable. Environment facts (the
token, the task schema, counts) are dated; re-check them with `qr describe task` and
`qr server info` when they look off. If a newer model handles a job well without a section, cut it.
