---
documentation_type: explanation
---

# SilverBullet Plugin (now Quire)

Bundles the `silverbullet` skill: how to work with Cam's knowledge base, which moved from
SilverBullet to **Quire** (https://quire.coder.cam) in December 2026, through the `qr` CLI. The
plugin and skill keep their old names so existing triggers ("my notes", "SilverBullet") still route.

This plugin is **highly personal**: it encodes Cam's server, space layout and conventions.

## Skills

### silverbullet

Triggers when the task involves Cam's notes: pages, wikilinks, backlinks, aspiring notes, orphans,
tags, the `qr` CLI (or the old `sb`/`zk` names), queries, page history, the Readwise/Zotero
highlights, or any reference to the user's notes/wiki/knowledge base.

Covers:

- Which `qr` command for which job, and the zk → qr recipes
- Running `qr` safely as an agent: JSON output, exit codes (5 conflict, 7 Library/ proposal), `--yes`
- Writing without a sync step: merge-safe append, strict edits that refuse a stale base
- The query language and read-only SQL over pages, tasks, links, tags and data blocks
- Mentions versus signatures, page history and the trash

## Requirements

- `qr` (quire-cli) on `$PATH`, logged in to https://quire.coder.cam (`qr login`; see `/sb-setup`
  in the silverbullet-workflow plugin)

## Version

0.5.0
