---
name: quire
description: |
  How Cam's notes work in Quire (https://quire.coder.cam), through Quire's MCP tools (the `qr` CLI
  is an optional fallback), and what the space contains. Use it for: pages, notes, or space
  content; wikilinks, backlinks, aspiring notes, orphans; searching, tagging, link analysis, or
  graph traversal; querying the index (SQL); page history and trash; tags and space layout; the
  Readwise or Zotero highlights and `#highlight` objects; or any mention of Quire, the Quire MCP,
  qr, quire.coder.cam, "my notes", "my knowledge base", "my wiki", "search my notes", "what links
  to X", or "orphan notes". Cam's conventions
  for tasks, hand-offs, the Captain's Log, and new project docs are in quire-workflow; a
  gardening/connection-hunting round is serendipity-gardening; enriching one Zotero paper is
  enrich-paper.
---

# Cam's notes in Quire

Cam's knowledge base lives in **Quire** (https://quire.coder.cam), a server that owns the pages:
there is no local mirror and no sync step.

**Use Quire's MCP tools.** They are the primary interface and need nothing installed. The server is
`https://quire.coder.cam/mcp`; its tools show up under whatever prefix the connection got
(`mcp__claude_ai_Quire_PKM__search` for the claude.ai connector "Quire PKM",
`mcp__quire__search` after `claude mcp add … quire …`, or an Enterprise connector's prefix). This
skill names tools bare (`search`, `read_page`): call them on whichever Quire server is connected.
No Quire MCP tools in the session? Run `/quire-setup`. The `qr` CLI does the same jobs and is only a
fallback ("Without the MCP" below); nothing here needs it.

Last verified against: claude-opus-5-5, Quire MCP (p33), 2026-12-17.

## Quick reference: which tool

| I need to… | MCP tool |
|---|---|
| Read a page | `read_page(path)`: text plus `hash` (the `base` for edits). Paths carry `.md` |
| Full-text search | `search(query, limit=20)`: ranked hits with snippets, up to 500 |
| Regex over page text | `grep(pattern, prefix, ignore_case, context, files_only, limit)` (Rust regex, every hit) |
| List a folder, a tag, recent edits | `list_pages(prefix, tag, modified_after, limit)` (newest first) |
| Anything a filter can't say (tags, links, dates, fields) | `query(sql, params)`: one read-only SQLite SELECT; recipes in [`references/query_recipes.md`](references/query_recipes.md) |
| Backlinks / outgoing links | `links(path, direction="in"\|"out"\|"both")` |
| Neighbourhood graph | `related(path, hops=1\|2)` |
| Random notes | `random_pages(count, prefix, tag, orphans_only)` |
| Today's (or a day's) Captain's Log | `daily(date)`; `daily(last=7)` lists recent days |
| Open tasks that @mention someone | `query` over `tasks` (see "Tasks" in the recipes) |
| Page history, an old version | `history(path)`, `read_version(path, seq)`; roll back with `restore_version` |
| Templates | `templates()`, then `create_page(path, template=…)` |
| Duet workflows | `workflow()` lists them, `workflow(name, arguments)` gives one (also MCP prompts) |

Writes: `begin_session(topic)` first, then `append`, `edit_page`, `write_page`, `create_page`,
`move_page`, `delete_page`, `delete_attachment`, `restore_version`, `capture`, `daily_append`,
each with `run=<id>`. Details below.

## Running the MCP tools

- **Paths** take `.md` (`Projects/Foo.md`); query results carry it, wikilinks don't. Hidden paths,
  `..` and backslashes are refused.
- **Results are compact JSON, paged.** A long page or list comes back cut with `next_offset`:
  call again with `offset` set to it. `read_page`, `daily` and `read_version` page by character.
- **Every call is bounded at 60 s.** A timeout says a write may still have landed: read the page
  back before retrying a write.
- **`query`** is SQL only (SQLite, one `SELECT`, read-only, 2 s budget). Bind values with
  `params` (a list for `?`, an object for `:name`) instead of pasting names into the SQL.
- The connection's token is Cam's (an OAuth grant or an API token in his name), so History
  records writes as his token plus the run. Sign what an agent writes (below).

## Writing

- **One run per task.** Call `begin_session(topic)` once ("Log entry for X", "New project Y") and
  pass the returned id as `run` to every write: History shows the writes under that topic and can
  revert them in one step. Without it, writes fall into the MCP session's or an idle run.
- **No sync.** A write lands on the server immediately and is indexed on save.
- `append(path, text, position="end"|"start")` is merge-safe: the server merges with a page that
  moved.
- `edit_page(path, old, new, base)` is **strict**: `old` must occur exactly once, and `base` is
  the `hash` from `read_page`. If the page changed since, nothing is written and the answer is
  `outcome: "stale"` with the page as it is now and its hash: redo the edit on that text. Never
  drop what someone else wrote in between.
- `write_page(path, text, base)` replaces a whole page, just as strict. `delete_page(path, base)`
  moves it to the trash.
- `create_page(path, text=…)` or `create_page(path, template="Library/Templates/X.md")`; an
  existing page is refused.
- **`Library/` writes become proposals**: the answer carries a note that it was stored for Cam to
  review on the code page. Not an error; tell him a proposal is waiting.
- Quire runs only its own `query[[…]]` blocks (its query language); other apps' widget or script
  syntax in a page is inert text.

## Queries

`query` takes SQLite over the index views. Columns (from the tool's own description):

- `pages(path, name, title, folder, size, mtime, modified, words, inlinks, outlinks, mentions, …)`
  plus typed frontmatter keys as columns (`state`, `priority`, `category`, `zoteroKey`, …)
- `links(page, target, resolved, heading, start, end, rel)`: `resolved` is the target page's
  path, NULL for an aspiring (unresolved) link
- `tags(page, tag)`: a child tag also lists its parent (`readwise/articles` → `readwise` too)
- `tasks(page, ord, start, end, state, mark, category, done, text, parent, attributes, attributes_raw, tags, mentions, page_hash)`
- `properties(page, key, value, type, item, source)`: `value` is JSON (`'"doing"'`); compare with
  `json_extract(value, '$') = 'doing'`
- `data_blocks(page, start, end, tag, item, data, color_name)`: `data` is JSON (`data ->> 'text'`)
- `types(page, type)`, `type_problems(page, type, field, reason)`

```sql
-- orphans in Z/
select path, words from pages where path like 'Z/%' and inlinks = 0 order by path
-- open tasks that mention cam
select page, substr(text, 1, 160) as text from tasks where category != 'done' and exists (select 1 from json_each(mentions) where lower(value) = 'cam')
-- one of Cam's own highlights, at random
select page, data ->> 'text' as text from data_blocks where tag = 'highlight' and coalesce(data ->> 'aiGenerated', 0) = 0 order by random() limit 1
-- pages with the most aspiring links
select page, count(*) from links where resolved is null group by page order by 2 desc limit 10
```

Task fields: `state`, `category` (`to do` / `in progress` / `done`; cancelled counts as done),
`mentions` (JSON array of names without `@`), `tags` (JSON array), `attributes` (JSON:
`attributes ->> 'priority'`). `like` ignores ASCII case; `json_each` unpacks an array. More recipes:
[`references/query_recipes.md`](references/query_recipes.md).

## Links, mentions, and signing

- An **`@mention`** in a task addresses someone: open tasks mentioning NAME are a `query` over
  `tasks.mentions`.
- A **signature** credits the author: end the text with ` -- @barbossa` (the CLI's `--sign`
  wrote exactly that; on the MCP you write it yourself). Quire indexes it as a mention too, so a
  *task* line carrying a signature also lands in the signer's inbox. Sign log entries; keep
  signatures off task lines (use `[author:: name]`).
- Short (aspiring) links resolve server-side; `links.resolved is null` lists the ones that don't.

## Space structure

The top folders (check live with `list_pages(prefix)` before assuming):

| Folder | Contents |
|---|---|
| `Readwise/` | Readwise books and articles with `#highlight` blocks (Quire's highlight-sync plugin) |
| `Zotero/` | Zotero papers with `#highlight` blocks (Cam's annotations, plus enrich-paper's AI picks) |
| `Z/` | Concept/idea notes (zettelkasten-style) |
| `Persuasion Techniques/` | Cognitive biases, fallacies, rhetoric, propaganda |
| `Journals/Captains Log/` | The shared day page (`daily`, `daily_append`) |
| `Projects/`, `Work/`, `Homelab/`, `People/`, `Sources/` | What they say |
| `AI Generated/` | Agent output (research, Barbossa reports, Duet pages) |
| `Barbossa/` | Barbossa's pages (swabs, Open Items for Cam) |
| `Library/` | Settings, templates (`Library/Templates/`), Duet workflows, plugins. Writes are proposals |
| `Scratch/` | Throwaway pages |

## Tags

The meaningful tags: content type (`bias`, `fallacy`, `propaganda`, `rhetoric`, `concept`,
`quote`, `person`, `project`), source (`readwise/articles`, `readwise/books`, `zotero/…`), meta
(`meta/template/page`), state (`state/0`), utility (`todo`, `reference`). Tags categorize; use
wikilinks for relationships. Don't create one-off tags. Counts:
`select tag, count(*) from tags group by tag order by 2 desc`.

## Data objects

Fenced `` ```#highlight `` blocks are rows in `data_blocks` with `tag = 'highlight'`. Tell the
source by key in `data`: Readwise (`readwiseId`, `text`, `readwiseNote`, …), Cam's Zotero
annotations (`zoteroKey`, `text`, `pdfPage`, `comment`, …), AI picks from enrich-paper
(`aiGenerated: true`, `reason`, `model`). The AI picks are not Cam's: filter with
`coalesce(data ->> 'aiGenerated', 0) = 0` when you mean his.

## Pitfalls

- **Don't fire the Readwise/Zotero syncs to test something**, and don't edit their plugin
  (another owner). A sync is a bulk write.
- `search` answers 20 hits unless `limit` asks for more (up to 500). For exhaustive text matches
  use `grep`.
- `random_pages` leaves out `Library/` unless the prefix names it. `search` includes `Library/`;
  add `page not like 'Library/%'` in SQL when templates' example tasks would be noise.

## Without the MCP

If no Quire MCP server is connected and `qr` (quire-cli) is on PATH and logged in, the same jobs
run from the shell: `qr page read|append|edit|create|write`, `qr search`, `qr grep`, `qr list`
(tag, link, orphan and date filters), `qr links`, `qr graph`, `qr query --sql "…"` (the same SQL engine) or the query
language (`qr query 'from pages where #bias random 3'`), `qr inbox --to cam`,
`qr daily "…" --sign barbossa`, `qr page history|diff|restore`, `qr trash`. Off a TTY it prints
JSON; exit 5 is a stale base, 7 a `Library/` proposal. `qr <command> --help` is current.

## Maintaining this skill

Taste here is small and durable: sign vs mention, lean tags, AI highlights are not Cam's. The rest
is environment fact, dated: the MCP tools' own descriptions (and `~/git_local/quire/docs/mcp.md`)
win when they disagree.
