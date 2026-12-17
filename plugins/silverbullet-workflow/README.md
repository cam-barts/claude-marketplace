---
documentation_type: explanation
---

# SilverBullet Workflow Plugin (now Quire)

Cam's daily-driver playbook for working with his notes from the CLI. They moved from SilverBullet
to **Quire** (https://quire.coder.cam) in December 2026; everything here uses the `qr` CLI. The
plugin, skill and command names stay as they were so muscle memory (`/sb-log`, `/sb-inbox`) and
triggers keep working. Where the `silverbullet` plugin is the reference manual (what `qr` does, what
the folders are), **this plugin is the action layer**: start a project from the template, pull open
tasks, append to the Captain's Log, search, garden, and set up `qr` on a fresh machine.

This plugin is **highly personal**: Cam's server, template locations (`Library/Templates/Project`),
his `@mention`-owned tasks, his shared day page.

## Skills

### silverbullet-workflow

Triggers on the action jobs: a new project from the template, pulling or handing off tasks (owned by
`@cam` / `@barbossa` mentions), a Captain's Log entry, checking what's waiting, crediting agent
writes, a write that got a 409 or became a `Library/` proposal, or first-time `qr` setup.

Covers:

- Identity: the default token is Cam's, so agent writes are signed (`--sign barbossa`, `[author:: barbossa]`)
- Tasks: `@mention` ownership, `[key:: value]` attributes, one canonical open-task SQL query, tasks vs bullets
- Hand-offs: `qr inbox`, hand-back tasks for Cam, signatures versus mentions, the unsigned-commit hand-off
- Project creation from `Library/Templates/Project`
- Captain's Log: the shared day page, one signed line per entry with `[result:: …]`
- Strict edits (exit 5), `Library/` proposals (exit 7), bulk edits through `qr export` / `qr push`

### serendipity-gardening

Cam's digital-gardening ritual. Deals a wide random hand of notes with the Serendipity page's
pickers (as Quire queries in `scripts/garden.py`), keeps the ones that talk to each other, and hunts
for non-obvious connections between them. Output is a deliberately **ephemeral** scratch page per
round under `AI Generated/Serendipity/`; Cam harvests the wikilinks by hand and deletes it. Duet runs
the same ritual as `Library/Duet/Serendipity Round`.

Covers:

- Two draw modes: uniform (`garden.py deal`) and orphan mode (`garden.py orphans`, notes with zero or
  one inbound link). Both skip records: `Jira/` mirrors, journals, transcripts, scratch and session pages
- The connection hunt: exact wikilinks plus why each link is illuminating rather than merely adjacent, ranked
- The ephemeral session page: frontmatter flags, warning admonition, template and voice guide in
  [`references/session_page.md`](skills/serendipity-gardening/references/session_page.md)
- The round-to-round feedback pass from `qr list --modified-after` and page history
- **Never edits content notes.** It proposes; Cam links.

## Slash commands

- `/sb-setup`: check `qr` is installed, configured and reaching the server; first-time setup steps.
- `/sb-tasks`: open work items for Cam (or Barbossa) from the canonical task query.
- `/sb-new-project`: a new project doc from `Library/Templates/Project`.
- `/sb-search`: search, choosing between `qr search`, `qr grep`, `qr list` and `qr query`.
- `/sb-log`: a signed entry on today's Captain's Log via `qr daily`.
- `/sb-inbox`: what's waiting for someone: `qr inbox` plus legacy-assigned tasks.
- `/sb-garden`: a serendipity gardening round.

## Requirements

- `qr` (quire-cli) on `$PATH`, logged in to https://quire.coder.cam (`/sb-setup`)
- `uv` for the gardening script
- The companion `silverbullet` plugin for the deeper `qr` reference

## Version

0.9.0
