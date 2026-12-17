---
description: Show what's waiting for someone in Quire (qr inbox), open @mentions plus the open tasks they own
argument-hint: [identity]
---

Answer "what's waiting for me?" in one pass: the open tasks that `@mention` someone (`qr inbox`,
the old Mention Inbox) plus tagged tasks still owned through the legacy `[assignee:: name]`
attribute. Run it at the start of a session to pick up hand-offs.

## Arguments

- `identity` (optional, default `cam`): `cam`, `barbossa`, or any name, with or without the `@`.
  (Without `--to`, `qr inbox` uses the token's own name, which is `Cam` for the default profile.)

## Steps

1. **Mentions:** open tasks that mention the name (matched case-insensitively; a task drops out
   once it is done):

   ```bash
   WHO=$(printf %s "${1:-cam}" | tr -d @ | tr A-Z a-z)
   [[ "$WHO" =~ ^[a-z0-9_-]+$ ]] || { echo "bad name: $WHO"; exit 2; }
   qr inbox --to "$WHO" --limit 200       # [{"page", "text", "state"}]
   ```

2. **Legacy-owned tasks:** tagged open tasks with `[assignee:: $WHO]` and no mention of the name:

   ```bash
   qr query --sql "
   select page, text, attributes ->> 'priority' as priority, attributes ->> 'created' as created
   from tasks
   where category != 'done' and page not like 'Library/%' and json_array_length(tags) > 0
     and lower(attributes ->> 'assignee') = '$WHO'
     and not exists (select 1 from json_each(mentions) where lower(value) = '$WHO')
   order by case lower(attributes ->> 'priority') when 'high' then 3 when 'medium' then 2 when 'low' then 1 else 0 end desc,
            created desc
   limit 50"
   ```

3. **Render** two short sections, each item linked to its source page (wikilink, no `.md`).
   Mentions from `Library/` pages (template examples) are noise: skip them.

   ```text
   ## Mentions (12)
   - [[Journals/Captains Log/2026-11-18]]: Order a Seagate IronWolf 8TB … (priority high)

   ## Owned, legacy assignee (5)
   | Priority | Page | Task | Created |
   ```

   If both are empty, say so in one line.

## When to use a mention versus a task

Work handed to someone is a tagged task with their `@name` in it (`- [ ] … @cam #agent …`), which
`/sb-tasks` and this command both surface. `[assignee:: cam]` is legacy: still read, never
written. A signature (`qr daily … --sign barbossa`, ` -- @barbossa`) is indexed as a mention too,
so a signed task line also shows up in the signer's inbox: keep signatures off task lines.

## See also

- [`/sb-tasks`](sb-tasks.md): the owned-task table
- [`task_patterns.md`](../skills/silverbullet-workflow/references/task_patterns.md): task anatomy, hand-off patterns
