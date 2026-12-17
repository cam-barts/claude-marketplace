---
description: Search Cam's notes in Quire, picking the Quire MCP search, grep, list_pages, links or query tool for the kind of search
argument-hint: <term> [fulltext|regex|tag|links|orphans|related|fields] [scope]
---

Search Cam's Quire space with the Quire MCP tools (whichever Quire server is connected; none: run
`/quire-setup`), choosing the tool for the job:

- **Words or a phrase** → `search` (ranked, with snippets)
- **Exact text or a pattern** → `grep` (regex over current text, every hit)
- **A folder, a tag, recent edits** → `list_pages`
- **Links of one page** → `links`, `related`
- **Orphans, fields, tasks, counts, anything else** → `query` (SQL)

## Arguments

- `term` (required): words, a quoted phrase, a regex, a tag, or a page path, depending on `kind`.
- `kind` (optional, default `fulltext`): `fulltext` | `regex` | `tag` | `links` | `orphans` |
  `related` | `fields`.
- `scope` (optional): a folder prefix, e.g. `Z/`, `Readwise/`, `Projects/`.

## Steps

1. **Pick the call** by `kind`:

   | kind | call |
   |---|---|
   | `fulltext` | `search(term, limit=25)` (filter hits to `scope` yourself; raise `limit` if that leaves few) |
   | `regex` | `grep(term, prefix=scope, ignore_case=True, limit=100)` (`files_only=True` for paths) |
   | `tag` | `list_pages(prefix=scope, tag=term)` |
   | `links` | `links(term + ".md", direction="in")` (backlinks; `"out"` for outgoing) |
   | `orphans` | `query("select path, words from pages where inlinks = 0 and path like :pre order by path", params={"pre": scope + "%"})` |
   | `related` | `related(term + ".md", hops=2)`, or the two-hop SQL in the `quire` skill's recipes |
   | `fields` | `query(...)` over `pages` / `properties`, e.g. `select path, modified from pages where state = 'doing'` |

2. **Mind the caps.** `search` returns 20 hits unless `limit` asks for more (up to 500). When
   completeness matters, use `grep`. A `next_offset` in an answer means more: call again with
   `offset`.

3. **Render** a compact list of wikilinks (paths without `.md`):

   ```text
   - [[Z/Decontextualization]]: the snippet or title
   - [[Z/Levels Of Proficiency]]
   ```

## When to pick which

| User asks | Use | Why |
|---|---|---|
| "find notes about X" | `search` | ranked full-text with snippets |
| "where did I write exactly 'X'" | `grep` | every literal or regex hit |
| "notes tagged X" | `list_pages(tag=X)` | tag filter (children included) |
| "what links to X" / "what does X link to" | `links(X, "in")` / `links(X, "out")` | the link index |
| "orphan notes in Z/" | `query` (orphans) | structural |
| "unlinked mentions of X" | `grep` the title, minus `links(X, "in")` | title named, not linked |
| "recent edits this week" | `list_pages(modified_after=…)` | dates |
| "all of Barbossa's open tasks" | `/quire-tasks barbossa` | needs the tasks view |

## Without the MCP

`qr search`, `qr grep`, `qr list` (`--tag`, `--orphan`, `--related`, `--mention X --no-link-to X`,
`--modified-after`), `qr links`, `qr query --sql "…"`.

## See also

- The companion `quire` skill and its `references/query_recipes.md`
- [`/quire-tasks`](quire-tasks.md): task-specific search
