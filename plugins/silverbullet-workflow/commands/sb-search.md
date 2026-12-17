---
description: Search Cam's notes in Quire, picking qr search, qr grep, qr list or qr query for the kind of search
argument-hint: <term> [fulltext|regex|tag|links|orphans|related|fields] [scope]
---

Search Cam's Quire space (formerly SilverBullet), choosing the `qr` command for the job:

- **Words or a phrase** → `qr search` (ranked, with snippets) or `qr list --match` (a page list)
- **Exact text or a pattern** → `qr grep` (regex over current text, every hit)
- **Tags, links, orphans, dates** → `qr list` filters (the old zk jobs)
- **Fields, tasks, counts** → `qr query` (query language) or `qr query --sql`

## Arguments

- `term` (required): words, a quoted phrase, a regex, a tag, or a page path, depending on `kind`.
- `kind` (optional, default `fulltext`): `fulltext` | `regex` | `tag` | `links` | `orphans` |
  `related` | `fields`.
- `scope` (optional): a folder prefix, e.g. `Z/`, `Readwise/`, `Projects/`.

## Steps

1. **Pick the command** by `kind` (add the scope as the PREFIX argument where shown):

   | kind | command |
   |---|---|
   | `fulltext` | `qr search "$TERM" --limit 25` (or `qr list $SCOPE --match "$TERM" --limit 25 --format-string oneline`) |
   | `regex` | `qr grep "$TERM" $SCOPE -i --limit 100` (`--files-only` for paths) |
   | `tag` | `qr list $SCOPE --tag "$TERM" --limit 25 --format-string oneline` |
   | `links` | `qr links "$TERM"` (backlinks; `--from` for outgoing) |
   | `orphans` | `qr list $SCOPE --orphan --limit 50 --format-string oneline` |
   | `related` | `qr list --related "$TERM" --limit 25 --format-string oneline` |
   | `fields` | `qr query 'from pages where state = "doing" select path, modified'` (write the query; `qr describe TAG` shows which fields exist) |

2. **Mind the caps.** `qr search` and `--match` return 20 hits unless `--limit` asks for more (up
   to 500); a scoped `--match` filters the top hits for the whole space, so a folder can come back
   short. When completeness matters, use `qr grep`.

3. **Render** a compact list of wikilinks (paths without `.md`):

   ```text
   - [[Z/Decontextualization]]: the snippet or title
   - [[Z/Levels Of Proficiency]]
   ```

## When to pick which

| User asks | Use | Why |
|---|---|---|
| "find notes about X" | `qr search` | ranked full-text with snippets |
| "where did I write exactly 'X'" | `qr grep` | every literal or regex hit |
| "notes tagged X" | `qr list --tag X` | tag filter (children included) |
| "what links to X" / "what does X link to" | `qr links X` / `qr links X --from` | server's link index |
| "orphan notes in Z/" | `qr list Z/ --orphan` | structural |
| "unlinked mentions of X" | `qr list --mention X --no-link-to X` | title named, not linked |
| "recent edits this week" | `qr list --modified-after "last monday" --sort modified-` | dates |
| "all of Barbossa's open tasks" | `/sb-tasks barbossa` | needs the tasks view |

## See also

- The companion `silverbullet` skill and its `references/zk_recipes.md`
- [`/sb-tasks`](sb-tasks.md): task-specific search
