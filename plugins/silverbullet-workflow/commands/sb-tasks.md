---
description: Pull Cam's (or Barbossa's) open tasks from Quire (qr query --sql over tasks), matching @mentions with a legacy assignee fallback (tagged tasks only, by design)
argument-hint: [assignee] [limit]
---

Pull the open work items for someone from Cam's Quire space. Renders a short table: priority,
page, task (truncated), created.

## Arguments

- `assignee` (optional, default `cam`): `cam`, `barbossa`, or any name, with or without the `@`.
  `*` drops the owner filter and shows every open work item.
- `limit` (optional, default `20`).

## Steps

1. **Build and run the canonical query** (the same SQL as
   [`task_patterns.md`](../skills/silverbullet-workflow/references/task_patterns.md#the-correct-query);
   keep the two in step). The name goes into SQL, so allow only a plain name:

   ```bash
   WHO=$(printf %s "${1:-cam}" | tr -d @ | tr A-Z a-z); LIMIT="${2:-20}"
   [[ "$WHO" == "*" || "$WHO" =~ ^[a-z0-9_-]+$ ]] || { echo "bad name: $WHO"; exit 2; }
   [[ "$LIMIT" =~ ^[0-9]+$ ]] || { echo "bad limit: $LIMIT"; exit 2; }
   OWNER="and (exists (select 1 from json_each(mentions) where lower(value) = '$WHO') or lower(attributes ->> 'assignee') = '$WHO')"
   [ "$WHO" = "*" ] && OWNER=""
   qr query --sql "
   select page, text, attributes ->> 'priority' as priority, attributes ->> 'created' as created
   from tasks
   where category != 'done' and page not like 'Library/%' and json_array_length(tags) > 0 $OWNER
   order by case lower(attributes ->> 'priority') when 'high' then 3 when 'medium' then 2 when 'low' then 1 else 0 end desc,
            created desc
   limit $LIMIT"
   ```

   JSON comes back as `{"columns", "rows", ...}`. Exit `3` is auth, anything else non-zero: run `/sb-setup`.

2. **Render** a compact table, sorted as the query returned it:

   | Priority | Page | Task | Created |
   |----------|------|------|---------|
   | high     | [[Projects/X]] | Truncated text... | 2026-11-20 |

   Truncate task text at ~80 characters and drop the trailing `[attr:: …]` noise. Link the page
   as a wikilink (no `.md`).

3. **Footer:** the count shown, and for the full mention-only view `qr inbox --to $WHO`
   (that one includes untagged tasks and leaves out legacy assignees).

## Why tagged only

A work item carries a channel tag (`#agent`, `#shared`, `#review`); untagged checkboxes are plan
steps. SilverBullet only indexed tagged tasks; Quire indexes every checkbox, so the query keeps the
old meaning with `json_array_length(tags) > 0`.

## See also

- [`task_patterns.md`](../skills/silverbullet-workflow/references/task_patterns.md): task anatomy
- [`/sb-inbox`](sb-inbox.md): what's waiting, mentions first
