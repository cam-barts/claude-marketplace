---
description: Pull Cam's (or Barbossa's) open tasks from Quire (the MCP query tool over tasks), matching @mentions with a legacy assignee fallback (tagged tasks only, by design)
argument-hint: [assignee] [limit]
---

Pull the open work items for someone from Cam's Quire space. Renders a short table: priority,
page, task (truncated), created.

## Arguments

- `assignee` (optional, default `cam`): `cam`, `barbossa`, or any name, with or without the `@`.
  `*` drops the owner filter and shows every open work item.
- `limit` (optional, default `20`).

## Steps

1. **Run the canonical query** with the Quire MCP `query` tool (whichever Quire server is
   connected; none: run `/quire-setup`). It is the same SQL as
   [`task_patterns.md`](../skills/quire-workflow/references/task_patterns.md#the-correct-query);
   keep the two in step. Lower-case the name, drop any `@`, and bind it and the limit as
   `params={"who": "cam", "n": 20}` (never paste them into the SQL):

   ```sql
   select page, text, attributes ->> 'priority' as priority, attributes ->> 'created' as created
   from tasks
   where category != 'done' and page not like 'Library/%' and json_array_length(tags) > 0
     and (exists (select 1 from json_each(mentions) where lower(value) = :who)
          or lower(attributes ->> 'assignee') = :who)
   order by case lower(attributes ->> 'priority') when 'high' then 3 when 'medium' then 2 when 'low' then 1 else 0 end desc,
            created desc
   limit :n
   ```

   For `*`, drop the `and (exists … = :who)` owner clause and bind only `n`. The answer is
   `{"columns", "rows", …}`; a `next_offset` means more rows than fit (call again with `offset`).

2. **Render** a compact table, sorted as the query returned it:

   | Priority | Page | Task | Created |
   |----------|------|------|---------|
   | high     | [[Projects/X]] | Truncated text... | 2026-11-20 |

   Truncate task text at ~80 characters and drop the trailing `[attr:: …]` noise. Link the page
   as a wikilink (no `.md`).

3. **Footer:** the count shown, and that `/quire-inbox` has the mention-only view (it includes
   untagged tasks and leaves out legacy assignees).

## Why tagged only

A work item carries a channel tag (`#agent`, `#shared`, `#review`); untagged checkboxes are plan
steps. Quire indexes every checkbox, so the query keeps only work items with
`json_array_length(tags) > 0`.

## Without the MCP

`qr query --sql "…"` runs the same SQL with the name and limit inlined (allow only
`^[a-z0-9_-]+$` names); `qr inbox --to NAME` is the mention-only view.

## See also

- [`task_patterns.md`](../skills/quire-workflow/references/task_patterns.md): task anatomy
- [`/quire-inbox`](quire-inbox.md): what's waiting, mentions first
