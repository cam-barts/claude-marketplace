---
name: silverbullet
description: |
  How Cam's notes work now that they live in Quire (https://quire.coder.cam, formerly SilverBullet),
  the `qr` CLI, and what the space contains. Use it for: pages, notes, or space content; wikilinks,
  backlinks, aspiring notes, orphans; searching, tagging, link analysis, or graph traversal (the old
  zk jobs, now `qr list` / `qr links` / `qr graph`); querying the index (`qr query`, SQL); page
  history and trash; tags and space layout; the Readwise or Zotero highlights and `#highlight`
  objects; or any mention of Quire, qr, SilverBullet, sb, zk, ~/silverbullet, bullet.coder.cam,
  "my notes", "my knowledge base", or "my wiki". Cam's conventions for tasks, hand-offs, the
  Captain's Log, and new project docs are in silverbullet-workflow; a gardening/connection-hunting
  round is serendipity-gardening; enriching one Zotero paper is enrich-paper.
---

# Cam's notes in Quire

Cam's knowledge base moved from SilverBullet to **Quire** (https://quire.coder.cam), a server
that owns the pages: there is no local mirror, no sync step, no zk index and no Space Lua.
SilverBullet (`sb`, `zk`, `~/silverbullet`, bullet.coder.cam) is **read-only**: never write to it.
Everything goes through the `qr` CLI (Quire also has an HTTP API; `qr` is the agent interface).

Last verified against: claude-opus-5-5, qr 0.1.0, 2026-12-17.

## Quick reference: which command

| I need to… | Use |
|---|---|
| Read a page | `qr page read PATH` (`--lines A:B`, `--numbers`) |
| Full-text search | `qr search "words"` (`"phrase"`, `path:`, `tag:`, `modified:`; 20 hits, up to 500 with `--limit`) |
| Regex over page text | `qr grep 'PATTERN' [PREFIX]` (ripgrep-style output; `-i`, `-C N`, `--files-only`) |
| List/filter pages (the zk list job) | `qr list [PREFIX] --tag … --orphan --link-to … --modified-after …` |
| Backlinks / outgoing links | `qr links PAGE` / `qr links PAGE --from` (`--unresolved` for aspiring links) |
| Link graph as JSON | `qr graph PAGE [--hops 2]`, `qr graph Z/`, `qr graph --tag bias` |
| What tags / fields exist | `qr tags`, `qr describe TAG`, `qr describe task` |
| Structured query | `qr query 'from pages where #bias random 3'` or `qr query --sql "select …"` |
| Open tasks that @mention someone | `qr inbox --to cam` |
| Append / edit / create / replace | `qr page append`, `qr page edit --old --new`, `qr page create`, `qr page write --base` |
| Today's day page | `qr daily` (read), `qr daily "entry" --sign barbossa` (append) |
| Page history, roll back | `qr page history PATH`, `qr page diff PATH SEQ`, `qr page restore PATH SEQ --yes` |
| Deleted pages | `qr trash list`, `qr trash restore`, `qr trash purge` |
| Bulk local edit | `qr export PREFIX DIR`, edit the files, `qr push DIR` |

`qr <command> --help` is current; trust it over this page. The zk → qr recipes:
[`references/zk_recipes.md`](references/zk_recipes.md).

## Running qr as an agent

- Output is **JSON whenever stdout isn't a TTY**; `--format human` for tables. `--fields a,b`
  trims top-level fields. Errors go to stderr as `{error, code, remediation}`.
- `--no-input` is implied without a TTY; destructive commands need **`--yes`** (exit 6 without).
- Exit codes: `0` ok · `1` general · `2` usage (and a bad query, with a caret) · `3` auth ·
  `4` not found · `5` conflict (exists, or a stale base) · `6` needs `--yes` · `7` **proposed**.
- The default profile's token is Cam's (`qr server info` shows the token name), so writes from an
  interactive session are recorded as `token:Cam` in history. Sign what an agent writes (below).
- Paths take or omit `.md`. Query results carry it (`Z/Threshold.md`); wikilinks don't.

## Writing

- **No sync.** A write lands on the server immediately and is indexed on save.
- `qr page append PATH "text"` (or stdin) is merge-safe: the server retries on a page that moved.
- `qr page edit PATH --old A --new B` is **strict**: a page changed since it was read is exit 5
  (HTTP 409) and nothing is written. Re-read and redo the edit; never force over it.
- `qr page write PATH --base HASH` replaces the whole page, refusing if it is no longer at HASH
  (`qr page read` gives the hash). Without `--base` it overwrites blindly: avoid.
- `qr page create PATH --text …` or `--template NAME`; an existing page is exit 5.
- **`Library/` writes become proposals** (exit 7): Cam applies them on the code page. That is not
  an error; tell him a proposal is waiting.
- Deletes go to the trash (`qr page delete PATH --yes`, then `qr trash list|restore|purge`).
- Don't write `${query[[…]]}` widgets, `space-lua` blocks or other SilverBullet-only syntax into a
  page expecting it to run. Quire has its own `query[[…]]` blocks in its query language (below).

## Queries

Two forms, both read-only over the index views (`pages`, `tasks`, `tags`, `links`,
`properties`, `data_blocks`, and `#tag` for data blocks):

```bash
qr query 'from pages where #bias and words < 200 order by modified desc limit 10 select path, words'
qr query 'from tasks where "cam" in mentions and category != "done" render count'
qr query 'from #highlight where not aiGenerated random 1 select page, text'
qr query --sql "select page, count(*) from links where resolved is null group by page order by 2 desc limit 10"
```

Query-language rules that bite: comparison is `=` (not `==`); a missing field is NULL and drops
out of `!=` (write `is not` to keep it); `contains` ignores case, `startsWith` doesn't;
`random N` replaces `order by` + `limit`; `order by priority desc` ranks high > medium > low.
Task fields: `state`, `category` (`to do` / `in progress` / `done`), `mentions` (names without
`@`), `tags`, and any `[key:: value]` attribute by name. The grammar is in
`~/git_local/quire/docs/core/query-language.md`.

## Links, mentions, and signing

- An **`@mention`** in a task addresses someone: open tasks mentioning NAME are `qr inbox --to NAME`.
- A **signature** (`qr daily … --sign barbossa`, rendered ` -- @barbossa`) credits the author.
  Quire indexes it as a mention too, so a *task* line carrying a signature also lands in the
  signer's inbox. Sign log entries; keep signatures off task lines (use `[author:: name]`).
- Short (aspiring) links resolve server-side; `qr links --unresolved` lists the ones that don't.

## Space structure

Same layout as the SilverBullet space (check live with `qr list PREFIX` before assuming):

| Folder | Contents |
|---|---|
| `Readwise/` | Readwise books and articles with `#highlight` blocks (Quire's highlight-sync plugin) |
| `Zotero/` | Zotero papers with `#highlight` blocks (Cam's annotations, plus enrich-paper's AI picks) |
| `Z/` | Concept/idea notes (zettelkasten-style) |
| `Persuasion Techniques/` | Cognitive biases, fallacies, rhetoric, propaganda |
| `Journals/Captains Log/` | The shared day page (`qr daily`) |
| `Projects/`, `Work/`, `Homelab/`, `People/`, `Sources/` | What they say |
| `AI Generated/` | Agent output (research, Barbossa reports, Duet pages) |
| `Barbossa/` | Barbossa's pages (swabs, Open Items for Cam) |
| `Library/` | Settings, templates (`Library/Templates/`), Duet workflows, plugins. Writes are proposals |
| `Scratch/` | Throwaway pages |

## Tags

The meaningful tags: content type (`bias`, `fallacy`, `propaganda`, `rhetoric`, `concept`,
`quote`, `person`, `project`), source (`readwise/articles`, `readwise/books`, `zotero/…`), meta
(`meta/template/page`), state (`state/0`), utility (`todo`, `reference`). Tags categorize; use
wikilinks for relationships. Don't create one-off tags. `qr tags` lists them with counts.

## Data objects

Fenced `` ```#highlight `` blocks are queryable items (`from #highlight`). Tell the source by key:
Readwise (`readwiseId`, `text`, `readwiseNote`, …), Cam's Zotero annotations (`zoteroKey`,
`text`, `pdfPage`, `comment`, …), AI picks from enrich-paper (`aiGenerated: true`, `reason`,
`model`). The AI picks are not Cam's: filter with `where not aiGenerated` when you mean his.

## Pitfalls

- **Don't fire the Readwise/Zotero syncs to test something**, and don't edit their plugin
  (another owner). Quire's highlight-sync keeps Cam's text outside its managed regions and
  pushes a changed `readwiseNote` back to Readwise, so the SilverBullet-era link clobbering is
  gone, but a sync is still a bulk write.
- `qr list --match` and `qr search` answer 20 hits unless `--limit` asks for more; a note on
  stderr says when a search was capped. For exhaustive text matches use `qr grep`.
- `list`, `links`, `graph`, `tags` and `grep` leave out `Library/` unless `--include-library` or a
  prefix under it.

## Maintaining this skill

Taste here is small and durable: sign vs mention, lean tags, AI highlights are not Cam's. The rest
is environment fact, dated; `qr <command> --help` wins when they disagree.
