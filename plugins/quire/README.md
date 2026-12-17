---
documentation_type: explanation
---

# Quire Plugin

Bundles the `quire` skill: how to work with Cam's knowledge base in **Quire**
(https://quire.coder.cam) through Quire's MCP tools. Nothing needs installing beyond a connected
Quire MCP server; the `qr` CLI is an optional fallback.

This plugin is **highly personal**: it encodes Cam's server, space layout and conventions.

## Skills

### quire

Triggers when the task involves Cam's notes: pages, wikilinks, backlinks, aspiring notes, orphans,
tags, queries, page history, the Readwise/Zotero highlights, the Quire MCP, `qr`, or any reference
to the user's notes/wiki/knowledge base.

Covers:

- Which MCP tool for which job (`search`, `grep`, `list_pages`, `links`, `related`, `query`, …)
- SQL recipes over the index views (tags, link analysis, orphans, dates, tasks, highlights):
  [`references/query_recipes.md`](skills/quire/references/query_recipes.md), each tested live
- Writes: one `begin_session` run per task, strict `edit_page`/`write_page` with a `base`, merge-safe
  `append`, `Library/` proposals
- Mentions versus signatures, page history and the trash

## Requirements

- A Quire MCP server connected in Claude Code (the claude.ai "Quire PKM" connector, or
  `claude mcp add --scope user --transport http quire https://quire.coder.cam/mcp`; see
  `/quire-setup` in the quire-workflow plugin)
- Optional: `qr` (quire-cli) for shell use

## Version

0.1.1
