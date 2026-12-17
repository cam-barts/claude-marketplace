---
name: serendipity-gardening
description: |
  Cam's digital-gardening ritual in his Quire notes (quire.coder.cam), run on Quire's MCP tools.
  Draw a wide random batch of notes using his Serendipity page's pickers, read them, then hunt for
  non-obvious connections between them and propose the exact wikilinks he could add. Output goes
  to a deliberately ephemeral scratch page per round; Cam harvests the links by hand and deletes it.
  Rounds chain: each new round opens with feedback on the edits he made after the last one.
  Use when Cam says he is bored, uninspired, or wants to garden, asks for a serendipity session, a
  gardening session, or a digital-gardening session, wants random notes surfaced for
  connection-making, says "let's go again" or "another round" mid-ritual, or invokes /quire-garden.
  Also fits "what should I be linking", "find connections in my notes", and gardening the orphans
  or thinly-linked notes that nothing points at (a bare "list my orphans" is one query).
  Do NOT use for targeted search, task triage, writing one specific note, or Zotero paper
  enrichment (that is enrich-paper).
---

# Serendipity Gardening

Cam built a [[Serendipity]] page to beat his own attentional bias: a wall of random pickers whose
whole job is showing him notes he is not already primed to look at. This skill is the conversational
half of that: use his pickers to deal a hand of notes, read them properly, and find what they are
secretly about. Duet runs the same ritual from claude.ai as the workflow
`Library/Duet/Serendipity Round` (`workflow("Serendipity Round")` shows it); keep the two in step.

**The connections are the main event.** Questions and seeds are supporting acts. A handful of
genuinely illuminating links beats a long shallow list every time.

Last verified against: claude-opus-5-5, Quire MCP (p33), 2026-12-17.

## Hard rules

These are Cam's, and they win over anything a companion skill says about editing the space.

1. **Write exactly one page: the session page.** Never edit a content note: not the body, not the
   frontmatter, not a `tags:` line, not a one-word "hygiene" fix, however obviously correct it is.
   Propose it and let Cam do it. That hands-on part is the part he enjoys, and taking it from him
   guts the ritual.
2. **The session page is disposable and must say so.** He harvests it and deletes it. Frontmatter
   carries `ephemeral: true` / `disposable: true` plus a warning admonition at the top.
3. **Additive and non-destructive**, *within the session page*. Never delete, move, or restructure
   anything in the space.
4. **Nothing goes to agent memory.** Cam said so explicitly, twice, in the original brief.
5. **Ground everything in his real material.** Quote his own notes back at him verbatim. Generic
   PKM advice is worthless here.
6. **Run the humanizer skill over the page before writing it.** He asked for this explicitly. Read
   it back and cut anything that sounds generated.

## Tools

Everything runs on the Quire MCP tools (whichever Quire server is connected; none: `/quire-setup`).
All reads except the one `create_page`:

- **Draw:** `query` with the picker SQL below (or `random_pages` for a quick plain draw).
- **Read:** `read_page(path)`; it pages long text with `next_offset`, so a giant page costs one
  call unless you ask for more.
- **Hunt:** `links(path)`, `related(path, hops=2)`, `search`, `grep`, and the two-hop / unlinked
  mention recipes in the `quire` skill's `query_recipes.md`.
- **Feedback pass:** `list_pages(modified_after=…)`, `history(path)`, `read_version(path, seq)`.

## Which round is this?

If Cam processed a previous round, the new one opens with feedback on his edits, not a fresh draw.
He may say so ("let's go again"). Otherwise look for earlier session pages:

```sql
select path, modified from pages
where path like 'AI Generated/Serendipity/%' or path like 'AI Generated/Duet/Serendipity%'
order by modified desc limit 10
```

A page from a recent round still there means he hasn't processed it (ask before dealing another);
none left right after a recent round means he processed and deleted it, so start with the feedback
pass. If you can't place a round in roughly the last two weeks, treat this as round 1; old pages
(the August rounds) are not a signal.

## Dealing the hand

Draw wide (about 30 notes) and cut to the dozen or so that have something to say to each other.
The pickers mirror the ones on the `Serendipity` page (`randomPage`, `randomBias`,
`randomConcept`, `randomFallacy`, `randomPropaganda`, `randomRhetoric`, `randomByCategory`). Each
is one `query` call; the default hand is **24 `page` + 4 `bias` + 3 `concept`**. Vary the themed
pickers round to round so consecutive rounds don't feel the same. Dedupe across pickers.

The `page` picker, which also drops records (Jira mirrors, journals and Captain's Logs,
transcripts, scratch and session pages) so they don't burn draw slots:

```sql
select path from pages
where path not like 'Library/%' and path not like 'Readwise/%'
  and path not like 'Persuasion Techniques/%'
  and path not in ('index.md', 'Serendipity.md')
  and path not like 'Jira/%' and path not like 'Journals/%' and path not like 'Barbossa/Captains Log/%'
  and path not like 'Transcripts/%' and path not like 'Scratch/%'
  and path not like 'AI Generated/Serendipity/%' and path not like 'AI Generated/Duet/%'
order by random() limit 24
```

The themed pickers (change the tag and the count):

```sql
-- bias / fallacy / propaganda / rhetoric
select path from pages where path in (select page from tags where tag = 'bias') order by random() limit 4
-- concept (the Persuasion Techniques concepts)
select path from pages
where path like 'Persuasion Techniques/%' and path in (select page from tags where tag = 'concept')
order by random() limit 3
-- articles / books (tag readwise/articles or readwise/books)
select path from pages
where path like 'Readwise/%' and path in (select page from tags where tag = 'readwise/articles')
order by random() limit 2
```

The uniform `page` draw leans on whatever folder is biggest (the `Work/CFA Repo Landscape/` mirror
shows up a lot); treat those like records unless one earns its place.

Records are dropped from the *draw*, not from the *space*. A ticket is sometimes exactly the right
place to land a connection, so search for those deliberately when hunting; just don't spend draw
slots on them.

Cut carefully: the pickers exist to defeat attentional bias, and a cut that optimises for a tight
theme quietly re-imposes it. A round where every kept note is the same idea *looks* successful and
is not. **Keep at least two notes that do not fit the through-line.** Prefer a note carrying Cam's
own marginal commentary or disagreement over a note that merely matches the theme.

**Orphan mode** (when he asks for orphans, neglected notes, or "the stuff that never comes up")
swaps the draw for this, thinnest first (`inlinks <= 0` for true orphans; `random_pages(count=14,
orphans_only=True)` is the quick version without the record skip):

```sql
select path, inlinks from pages
where inlinks <= 1
  and path not like 'Library/%' and path not like 'Readwise/%'
  and path not like 'Persuasion Techniques/%'
  and path not in ('index.md', 'Serendipity.md')
  and path not like 'Jira/%' and path not like 'Journals/%' and path not like 'Barbossa/Captains Log/%'
  and path not like 'Transcripts/%' and path not like 'Scratch/%'
  and path not like 'AI Generated/Serendipity/%' and path not like 'AI Generated/Duet/%'
order by random() limit 14
```

The two modes cover different universes: the `concept` picker returns `Persuasion Techniques/`
pages, which orphan mode excludes by prefix, and a good share of zero-inbound pages are `Zotero/`
papers nothing links to yet.

**Do not reflexively discard Zotero pages.** An *enriched* one (it has an `## Enrichment` block with
"Impact highlights", now `#highlight` objects flagged `aiGenerated`) carries pulled quotes with
page-level commentary and is some of the richest material in the space: three of the four Zotero
pages in the 2026-08-12 round produced connections, all from their enrichment quotes. An
*unenriched* one is frontmatter and an abstract; that is the one to discard, or hand to
`/enrich-paper`.

## Reading the hand

Read the pages properly. Stubs, cheap to spot by size (`words` comes back from the orphan draw,
`list_pages` and `random_pages`), are often the easiest useful thing to hand him (a good phrase
sitting in an empty room); past rounds' best seeds were abandoned one-liners. Don't page through
greedy pages past the first answer: a draw can hand you a 26KB work doc or four lines of thought
inside an excalidraw blob. On a Zotero page, read `## Enrichment` first. Worth reporting: empty
stubs, notes cold for years, and Cam's own margin disagreements with a note's premise.

**Existence-check every link before proposing it, by name, not by guessed path.** Folders don't
follow from a concept's name, and a guessed path returns a false "aspiring" that has you propose
duplicating a note that already exists. For `[[Path|Alias]]`, check the path. One query, the stem
bound as a param:

```sql
select path from pages where name like '%' || :stem || '%' limit 3
```

No rows means aspiring. Aspiring links are fine to propose if you say so; avoid bare generic
titles like `[[Real]]` that will collide with future use of the word.

## The hunt

**Connections (the main event).** Non-obvious links *between* the surfaced notes, and out to
existing ones. The shapes that land: "these two are secretly the same idea", "X reframes Y", "this
pattern recurs across A, B and C". For each, name the exact wikilinks and say **why the link is
illuminating, not merely adjacent**. Rank them and say which one is the find. A verified concrete
finding beats a cleverer speculative one; do not bury a useful link under an interesting one.

**Questions worth sitting with.** Provocative and specific, built from what the notes actually say.
The best ones use his own words as the pivot, and are often uncomfortable.

**Worth writing down.** Gaps the draw exposed: a concept referenced everywhere that has no page, a
synthesis note bridging a cluster, a stub to either write or kill.

His territory, for grounding: homelab and SRE, epistemics and the Codex Vitae, BASB and PKM,
Stoicism, persuasion and cognitive bias, leadership and mentoring, and his own projects.

State claims plainly, but do not manufacture certainty about *his* history or motives. "You built
this field to do X" is an overreach when he may have inherited it from an Obsidian template. Be
direct about what the notes say, careful about why he wrote them.

## Writing the page

Read [`references/session_page.md`](references/session_page.md) for the template and voice first.
Path: `AI Generated/Serendipity/Session — YYYY-MM-DD.md`, with a ` (Round 2)` suffix for later
rounds the same day. Never under `Library/` (a write there becomes a proposal). Six thin
connections are worse than three that land.

```text
begin_session("Serendipity round YYYY-MM-DD")   → run
create_page("AI Generated/Serendipity/Session — YYYY-MM-DD.md", text=<page>, run=run)
```

A refusal because the page exists means another round today: add the round suffix, never
overwrite. The connection's token is Cam's, so `generator: Barbossa` in the frontmatter is what
credits the agent.

## Reporting back

Don't just point at the page. Relay the goods: the draw, the sharpest question or two quoted, the
best connections with their exact wikilinks, the top seed. Close with an offer of another round:
`Ready to go again whenever, or leave it here.`

## Rounds 2+: the feedback pass

This is what makes it a practice instead of a one-off. Before dealing, grade what he did with the
last page. Find what he changed since that round and read those notes:

```sql
select path, modified from pages
where modified >= :since
  and path not like 'Journals/%' and path not like 'Readwise/%' and path not like 'Zotero/%'
order by modified desc limit 50
```

(`:since` is the last round's date, `YYYY-MM-DD`.) Then `history(path)` and
`read_version(path, seq)` against `read_page(path)` to see what each edit was. The sync plugins
rewrite `Readwise/` and `Zotero/` pages on their own, hence the excludes; drop one if he was
enriching papers.

- **Say when his call beat yours, and mean it.** (Once he swapped a suggested link for a better one;
  that got said plainly.)
- **Flag aspiring links he created** that are too generic to survive (`links(path, "out")`, rows
  with `resolved` null).
- **Note frontmatter the editor stripped on save** (`note_type`, `last-reviewed`).
- Untagged new notes still surface in the main draw (the `page` picker reads every page); missing
  `tags:` only hides a note from the *themed* pickers. Worth one mention, not a campaign, and never
  something you fix yourself (rule 1).
- He deletes frontmatter deliberately sometimes, an Obsidian holdover. Do not nag twice about it.

Then run the next round normally. Let threads carry across rounds: when the dice return a note he
just wrote, say so and build on it.

## Ending

He ends it himself, usually by stopping. Do not push for another round beyond the one-line offer.

## Without the MCP

`qr query --sql "…"` runs every SQL here unchanged (inline `:stem` / `:since`); `qr page read`,
`qr links`, `qr page history|diff`, and `qr page create PATH < page.md` cover the rest.

## Maintaining this skill

The hard rules, the two-misfits rule, the voice, and the feedback etiquette are Cam's taste and
stay. Picker SQL, folder prefixes, and the record skip-list are environment facts: re-check with
the `bias` picker at `limit 1` (it should return one `Persuasion Techniques/` page).
