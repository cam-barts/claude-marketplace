---
documentation_type: explanation
---

# Quire Workflow Plugin

Cam's daily-driver playbook for his notes in **Quire** (https://quire.coder.cam), on Quire's MCP
tools. Where the `quire` plugin is the reference manual (what the tools do, what the folders are),
**this plugin is the action layer**: start a project from the template, pull open tasks, append to
the Captain's Log, search, garden, and connect the Quire MCP on a fresh machine. The `qr` CLI is an
optional fallback; nothing requires it.

This plugin is **highly personal**: Cam's server, template locations (`Library/Templates/Project`),
his `@mention`-owned tasks, his shared day page.

## Skills

### quire-workflow

Triggers on the action jobs: a new project from the template, pulling or handing off tasks (owned by
`@cam` / `@barbossa` mentions), a Captain's Log entry, checking what's waiting, crediting agent
writes, a stale edit or a `Library/` proposal, or first-time setup.

Covers:

- Identity: the connection's token is Cam's, so agent writes go under one `begin_session` run and
  are signed (` -- @barbossa` on log entries, `[author:: barbossa]` on tasks)
- Tasks: `@mention` ownership, `[key:: value]` attributes, one canonical open-task SQL query, tasks vs bullets
- Hand-offs: the inbox, hand-back tasks for Cam, signatures versus mentions, the unsigned-commit hand-off
- Project creation from `Library/Templates/Project.md` with `create_page(template=…)`
- Captain's Log: the shared day page via `daily_append`, one signed line per entry with `[result:: …]`
- Strict edits (`outcome: "stale"`), `Library/` proposals, timeouts

### serendipity-gardening

Cam's digital-gardening ritual. Deals a wide random hand of notes with the Serendipity page's
pickers (as SQL for the MCP `query` tool), keeps the ones that talk to each other, and hunts for
non-obvious connections between them. Output is a deliberately **ephemeral** scratch page per
round under `AI Generated/Serendipity/`; Cam harvests the wikilinks by hand and deletes it. Duet runs
the same ritual as `Library/Duet/Serendipity Round`.

Covers:

- Two draw modes: uniform pickers and orphan mode (notes with zero or one inbound link). Both skip
  records: `Jira/` mirrors, journals, transcripts, scratch and session pages
- The connection hunt: exact wikilinks plus why each link is illuminating rather than merely adjacent, ranked
- The ephemeral session page: frontmatter flags, warning admonition, template and voice guide in
  [`references/session_page.md`](skills/serendipity-gardening/references/session_page.md)
- The round-to-round feedback pass from recent edits and page history
- **Never edits content notes.** It proposes; Cam links.

## Slash commands

- `/quire-setup`: check a Quire MCP server is connected and answering; how to add one.
- `/quire-tasks`: open work items for Cam (or Barbossa) from the canonical task query.
- `/quire-new-project`: a new project doc from `Library/Templates/Project.md`.
- `/quire-search`: search, choosing between `search`, `grep`, `list_pages`, `links` and `query`.
- `/quire-log`: a signed entry on today's Captain's Log via `daily_append`.
- `/quire-inbox`: what's waiting for someone: open @mentions plus legacy-assigned tasks.
- `/quire-garden`: a serendipity gardening round.

## Requirements

- A Quire MCP server connected in Claude Code (`/quire-setup`)
- The companion `quire` plugin for the deeper reference
- Optional: `qr` (quire-cli) for shell use

## Version

0.1.1
