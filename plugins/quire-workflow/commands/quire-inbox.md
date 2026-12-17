---
description: Show what's waiting for someone in Quire (the old qr inbox), open @mentions plus the open tasks they own
argument-hint: [identity]
---

Answer "what's waiting for me?" in one pass: the open tasks that `@mention` someone (the old
`qr inbox` / Mention Inbox) plus tagged tasks still owned through the legacy `[assignee:: name]`
attribute. Run it at the start of a session to pick up hand-offs.

## Arguments

- `identity` (optional, default `cam`): `cam`, `barbossa`, or any name, with or without the `@`.

## Steps

Both are calls to the Quire MCP `query` tool (whichever Quire server is connected; none: run
`/quire-setup`). Lower-case the name, drop any `@`, and bind it as `params={"who": "cam"}`.

1. **Mentions:** open tasks that mention the name, outside `Library/` (template examples are
   noise); a task drops out once it is done:

   ```sql
   select page, substr(text, 1, 160) as text, state, attributes ->> 'priority' as priority
   from tasks
   where category != 'done' and page not like 'Library/%'
     and exists (select 1 from json_each(mentions) where lower(value) = :who)
   order by page
   ```

2. **Legacy-owned tasks:** tagged open tasks with `[assignee:: name]` and no mention of the name:

   ```sql
   select page, text, attributes ->> 'priority' as priority, attributes ->> 'created' as created
   from tasks
   where category != 'done' and page not like 'Library/%' and json_array_length(tags) > 0
     and lower(attributes ->> 'assignee') = :who
     and not exists (select 1 from json_each(mentions) where lower(value) = :who)
   order by case lower(attributes ->> 'priority') when 'high' then 3 when 'medium' then 2 when 'low' then 1 else 0 end desc,
            created desc
   limit 50
   ```

3. **Render** two short sections, each item linked to its source page (wikilink, no `.md`).

   ```text
   ## Mentions (12)
   - [[Journals/Captains Log/2026-11-18]]: Order a Seagate IronWolf 8TB … (priority high)

   ## Owned, legacy assignee (5)
   | Priority | Page | Task | Created |
   ```

   If both are empty, say so in one line. A `next_offset` in an answer means more rows: page on.

## When to use a mention versus a task

Work handed to someone is a tagged task with their `@name` in it (`- [ ] … @cam #agent …`), which
`/quire-tasks` and this command both surface. `[assignee:: cam]` is legacy: still read, never
written. A signature (` -- @barbossa` at the end of a log entry) is indexed as a mention too, so a
signed task line also shows up in the signer's inbox: keep signatures off task lines.

## Without the MCP

`qr inbox --to NAME --limit 200` is step 1 (it includes `Library/`); `qr query --sql "…"` runs
step 2 with the name inlined (allow only `^[a-z0-9_-]+$`).

## See also

- [`/quire-tasks`](quire-tasks.md): the owned-task table
- [`task_patterns.md`](../skills/quire-workflow/references/task_patterns.md): task anatomy, hand-off patterns
