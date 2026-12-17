# Query recipes, on Quire's MCP

Finding, filtering and link analysis are Quire MCP calls: the simple ones have a tool
(`search`, `grep`, `list_pages`, `links`, `related`, `random_pages`), the rest are one SQL
`SELECT` through the `query` tool. Every SQL below ran against the live index on 2026-12-17 in
about half a second, well inside the 2 s budget.

Paths in SQL carry `.md` (`'Z/Apprenticeship.md'`). Bind names you didn't write yourself with
`params` (`:p` with `params={"p": "Z/Apprenticeship.md"}`) instead of pasting them into the SQL.
Add `and path not like 'Library/%'` (or `page not like …`) when settings and templates are noise;
the views include `Library/`. Nothing needs reindexing: the server indexes every write.

## Searching notes

| Job | MCP |
|---|---|
| words | `search("deliberate practice", limit=50)` (words ANDed, ranked, snippets) |
| a phrase | `search('"Confirmation Bias"')` (a phrase) |
| regex over text | `grep('^## .+', files_only=True)`; `prefix="Z/"` scopes it; `ignore_case`, `context` |
| scope to a folder | `list_pages(prefix="Readwise/")` |

`search` answers 20 hits unless `limit` says more (up to 500); exhaustive text matching is `grep`.

## Tags

```sql
-- every tag with counts
select tag, count(*) as pages from tags group by tag order by pages desc
-- tagged X (a parent tag also matches its children: 'readwise' includes 'readwise/articles')
select page from tags where tag = 'bias'
-- X OR Y
select distinct page from tags where tag in ('bias', 'fallacy')
-- X AND Y
select page from tags where tag in ('bias', 'fallacy') group by page having count(distinct tag) = 2
-- tagless pages
select path from pages where path not in (select page from tags) and path not like 'Library/%'
-- the frontmatter fields pages carry (the old `describe`)
select key, count(*) from properties where page in (select page from tags where tag = 'bias') group by key order by 2 desc
```

`list_pages(tag="bias")` is the quick form of the second one.

## Link analysis

```sql
-- orphans (no incoming links) in a folder
select path, words from pages where inlinks = 0 and path like 'Z/%' order by path
-- every link to a missing page (aspiring links)
select page, target from links where resolved is null and page not like 'Library/%' order by page
-- A links to B but B doesn't link back
select l.page, l.resolved from links l
where l.resolved is not null and l.resolved != l.page and l.page like 'Z/%'
  and not exists (select 1 from links b where b.page = l.resolved and b.resolved = l.page)
-- two links away from :p, not linked directly (the old --related)
select distinct b.resolved as path from links a join links b on b.page = a.resolved
where a.page = :p and b.resolved is not null and b.resolved != :p
  and b.resolved not in (select resolved from links where page = :p and resolved is not null)
-- everything that reaches :p within 3 hops (the old --link-to --recursive)
with recursive r(p, d) as (
  select page, 1 from links where resolved = :p
  union select l.page, r.d + 1 from links l join r on l.resolved = r.p where r.d < 3)
select p as path, min(d) as distance from r group by p order by distance, path
```

Single-page jobs have tools: `links(path, direction="in")` (who links to it),
`links(path, direction="out")` (what it links to; `resolved` null = aspiring),
`related(path, hops=2)` (the neighbourhood as nodes and links, the old `qr graph`).

## Mentions (unlinked references)

No view holds "names the title without linking". Do it in two calls: `grep` for the title
(`grep('Confirmation Bias', ignore_case=True, files_only=True)`), then drop the pages that
`links(path, direction="in")` already lists.

## Dates and fields

`modified` is ISO UTC text, so string comparison works.

```sql
-- changed since a date, newest first, without the sync-managed folders
select path, modified from pages
where modified >= '2026-12-10'
  and path not like 'Journals/%' and path not like 'Readwise/%' and path not like 'Zotero/%'
order by modified desc
-- frontmatter: typed keys are columns on pages; any key is in properties (value is JSON)
select path, modified from pages where state = 'doing' order by modified desc
-- any frontmatter key, through properties
select page from properties where key = 'status' and json_extract(value, '$') = 'active'
-- stubs
select path, words from pages where path like 'Z/%' and words < 50 order by random() limit 10
-- does a page with this name exist anywhere (folders can't be guessed)
select path from pages where name like '%' || :stem || '%' limit 3
```

`list_pages(modified_after="2026-12-10")` is the quick form of the first one.

## Tasks

```sql
-- open tasks that @mention cam (the old `qr inbox --to cam`)
select page, substr(text, 1, 160) as text, state from tasks
where category != 'done' and page not like 'Library/%'
  and exists (select 1 from json_each(mentions) where lower(value) = 'cam')
```

The canonical owned-task query (mention or legacy assignee, tagged only) is in the
quire-workflow skill's `task_patterns.md`.

## Random draws

`random_pages(count, prefix, tag, orphans_only)` for the simple cases; SQL `order by random()
limit N` for anything with exclusions or `inlinks <= 1`. The gardening pickers are in the
serendipity-gardening skill.

## Without the MCP

`qr list` takes these filters directly (`--tag`, `--orphan`, `--link-to`, `--linked-by`,
`--related`, `--mention`, `--missing-backlink`, `--modified-after`, `--sort`), and
`qr query --sql "…"` runs every SQL above unchanged (inline the `:p` values; `qr` has no params).
`qr list --help` has the full list.
