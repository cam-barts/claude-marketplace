---
name: quire-workflow
description: |
  Cam's conventions for doing things in his notes in Quire (quire.coder.cam), through Quire's MCP
  tools (the `qr` CLI only as a fallback): starting a
  new project doc from the Project template, pulling, filing, or handing off tasks (owned by an
  `@cam` / `@barbossa` mention), appending to today's Captain's Log (the shared day page, signed),
  checking what's waiting (the Mention Inbox), crediting authorship
  with a signature, writing as Barbossa, a stale edit or a Library/ proposal on a write, and
  first-time setup on a fresh machine (connecting the Quire MCP). Use it for "new project for X",
  "what's on my plate", "Barbossa's backlog", "log this", "Captain's Log", "anything for me", "hand
  this back to Cam", swabs, or "my inbox". For how the tools work, searching notes, queries, or the
  space layout, use the quire skill instead. Not for plugin development or browser-side work.
---

# Quire workflow

The `quire` skill says how Quire's MCP tools work. This one holds Cam's conventions for the
jobs below. Tools are named bare (`daily_append`, `query`): use them on whichever Quire MCP server
is connected (the claude.ai "Quire PKM" connector, a `quire` server added with `claude mcp add`, or
an Enterprise connector). None connected: run `/quire-setup`.

Last verified against: claude-opus-5-5, Quire MCP (p33), 2026-12-17.

## Identity: agent writes are Barbossa's, signed

Barbossa is the name of Cam's agent; `claude-code` is only the harness and does not belong on new
work. The MCP connection carries **Cam's token** (his OAuth grant or API token), so History records
a write as his token plus the run, and nothing in the text says an agent wrote it. So:

- **One run per task**: `begin_session(topic)` before the first write, and pass its id as `run`
  to every write. History then groups the task's writes under the topic and can revert them in one
  step.
- **Credit in the text**: end a log entry with ` -- @barbossa` (the MCP has no `--sign`; you write
  the signature), and put `[author:: barbossa]` on tasks. (Duet signs `-- @duet`; Barbossa's own
  scheduled runs use their own token.)

## Jobs

### New project

Start from `Library/Templates/Project.md` rather than a blank page (`/quire-new-project` scaffolds
it: `create_page("Projects/<Name>.md", template="Library/Templates/Project.md", run=…)`). The
template is a starting place, not handcuffs: adapt sections, and leave ones that don't apply empty.
"Intermediate Packets" in particular stays empty unless there is reusable output with value outside
the project. Details: [`references/project_template.md`](references/project_template.md).

### Tasks

Ownership is an `@name` mention (`@cam`, `@barbossa`) placed after the task text and before the
`#tags` and `[attributes]`; that is what reaches the inbox. Attributes use a **double colon**:
`[priority:: high]`. `[assignee:: x]` is legacy: still read on
older tasks, never written. A work item carries an inline channel tag (`#agent`, `#shared`,
`#review`); an untagged checkbox is a plan step. Quire indexes every checkbox, so a mention on an
untagged one still lands in the inbox: never put a mention on a plan step.

The canonical open-task query (mention or legacy assignee, tagged, open, outside `Library/`) is SQL
for the `query` tool in [`references/task_patterns.md`](references/task_patterns.md#the-correct-query);
`/quire-tasks` and `/quire-inbox` run it. A task implies action and an owner. Considerations,
observations, and "look into this" items stay as bullets.

### Captain's Log

One page per day at `Journals/Captains Log/YYYY-MM-DD`, **shared by Cam and every agent**: there is
no separate agent log. `daily_append(text, run=…)` adds a timestamped bullet under today's
`## Captures` (`* [time:: HH:MM] text`); `daily()` reads today's page, `daily(date="YYYY-MM-DD")`
another day, `daily(last=7)` lists the last days. An entry is **one line**: the work with a link to
the page it touched, a `[result:: …]` attribute, the outcome in a sentence or two, then
` -- @barbossa`. A longer write-up belongs on the project page, linked from the entry. Work left for
Cam is a separate `daily_append(text, task=True, run=…)` entry with an `@cam` mention and **no**
signature (a signature on a task line is a mention too). `/quire-log` has the format. The day roll-up
is retired (Duet answers "what happened yesterday" on request).

### Hand-offs

- **Picking up:** `/quire-inbox` shows the open tasks waiting on someone. Worth running at the start of
  a session.
- **Handing back:** end with a task Cam can act on cold: what, where, and how (repo, branch, the
  exact command). `- [ ] … @cam #agent [author:: barbossa] [created:: YYYY-MM-DD] [priority:: …]`
- **Crediting vs addressing:** ` -- @barbossa` credits the author; an `@mention` in a task asks
  someone to act. Sign log entries, never task lines.
- **Commits you can't sign:** commit on a feature branch, never `main`, and file the signing task.
  See [`references/task_patterns.md`](references/task_patterns.md#the-unsigned-commit-handoff).

### Writes that don't land

- **`outcome: "stale"` from `edit_page` / `write_page`:** the page changed since the `base` you
  read (`delete_page` refuses with an error instead). Nothing was written; the answer carries the page now and its hash. Redo the
  edit on the new text, and never drop what someone else wrote in between. `append` and
  `daily_append` merge by themselves and don't hit this.
- **A `Library/` write answers with a proposal note:** not an error; tell Cam a proposal is waiting
  for him to apply on the code page.
- **A timeout (60 s):** the write may still land. Read the page back before retrying, or the entry
  goes in twice.
- **Bulk edits:** one `begin_session` run around the whole batch of `edit_page` calls, so History
  can revert it in one step. Propose the plan first (below). (With `qr`, `qr export` / `qr push` is
  the offline route.)

## Cam's collaboration rules

- **Report-only first for destructive ops.** Bulk deletes, mass edits, anything irreversible:
  propose the plan, wait for explicit approval, then execute.
- **Verify before relaying** a sub-agent's claim; check the diff or output.
- **Captain framing.** Cam addresses agents as Captain and is addressed as same; light pirate
  vocabulary is welcome but not overdone.

## Without the MCP

With `qr` installed and logged in instead: `qr daily "…" --sign barbossa` (log), `qr daily --task
"…"`, `qr inbox --to cam`, `qr query --sql "…"` (the same SQL), `qr page create PATH --template
Project`, `qr page edit PATH --old A --new B` (exit 5 = stale, 7 = `Library/` proposal).

## References

- [`references/task_patterns.md`](references/task_patterns.md): task anatomy, the canonical query, hand-off patterns
- [`references/project_template.md`](references/project_template.md): what the Project template has, what to fill

## Maintaining this skill

Taste (the rules above, the template stance, tasks vs bullets) is durable. Environment facts (the
token, the task schema, counts) are dated; re-check them with `query` over `tasks` and the MCP
tools' own descriptions when they look off. If a newer model handles a job well without a section,
cut it.
