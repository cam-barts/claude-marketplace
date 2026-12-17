# Cam's Claude Code Marketplace

Personal plugins for working with Cam's notes from Claude Code: the `quire` plugins for his Quire
space (https://quire.coder.cam), and the older `silverbullet` plugins for a SilverBullet space.

## Installation

```bash
/plugin install cam-marketplace@github:cam-barts/claude-marketplace
```

Or install individual plugins:

```text
/plugin install quire@cam-marketplace
/plugin install quire-workflow@cam-marketplace
/plugin install silverbullet@cam-marketplace
/plugin install silverbullet-workflow@cam-marketplace
```

## Plugins

### quire

Reference skill for Cam's notes in Quire, on Quire's MCP tools: which tool for which job, tested
SQL recipes over the index (tags, links, orphans, tasks, highlights), strict edits and
`begin_session` runs, `Library/` proposals, mentions versus signatures. The `qr` CLI is an optional
fallback. Highly personal.

**Skill:** `quire`: triggers on Quire, the Quire MCP, `qr`, wikilinks, backlinks, or the user's
notes/wiki/knowledge base.

**Version:** 0.1.1

---

### quire-workflow

Action-oriented companion to `quire`: Cam's conventions for starting projects from the template,
pulling and handing off `@mention`-owned tasks, signed Captain's Log entries on the shared day page,
searching, gardening, and connecting the Quire MCP on a fresh machine. Everything runs on the MCP
tools; `qr` is optional.

**Commands:**

- `/quire-setup`: check a Quire MCP server is connected and answering; how to add one
- `/quire-tasks`: open work items owned by an `@name` (legacy `[assignee::]` as fallback)
- `/quire-inbox`: what's waiting for someone (open @mentions plus legacy-assigned tasks)
- `/quire-new-project`: a new project doc from `Library/Templates/Project.md`
- `/quire-search`: search, picking `search`, `grep`, `list_pages`, `links` or `query`
- `/quire-log`: a signed entry on today's Captain's Log
- `/quire-garden`: a serendipity gardening round

**Skills:** `quire-workflow` (the action jobs) and `serendipity-gardening` (deal random notes, hunt
non-obvious connections, propose exact wikilinks on an ephemeral scratch page; never edits content
notes).

**Version:** 0.1.1

---

### silverbullet

Skill bundle for working with Cam's SilverBullet knowledge base. Encodes paths, the server URL, and Lua function names — highly personal; useful as a reference for similar setups but not turnkey for others.

**Key Features:**

- Decision table for picking between `sb`, `zk`, and direct file edits
- `sb sync` workflow for pushing edits to the server
- Space Lua evaluation and SilverBullet object index queries
- `zk` search, link traversal, tag management, graph analysis

**Skill:** `silverbullet` - Triggers on SilverBullet, wikilinks, backlinks, `sb`/`zk` CLI usage, or references to the user's notes/wiki/knowledge base

**Version:** 0.6.0

---

### silverbullet-workflow

Action-oriented playbook companion to `silverbullet`. Where the reference plugin says what the tools are, this one says what to do with them — Cam's daily CLI workflows for starting projects, pulling tasks, appending Captain's Log entries, searching the space, and getting set up on a fresh machine. Bundles the correct `done == false` task query (replaces the older `status == "open"` form that silently returned empty), the Project template scaffold rule, and the three Space Lua sharp edges that have cost the most time.

**Key Features:**

- First-time CLI setup detection — checks `sb`/`zk` on PATH, env vars, config, server reachability; surfaces install instructions when missing
- Slash commands for the daily-driver moves: `/sb-setup`, `/sb-tasks`, `/sb-new-project`, `/sb-search`, `/sb-log`, `/sb-garden`
- Encodes Cam's collaboration patterns from memory — templates as starting places, tasks vs bullets, `@mention` task ownership, report-before-commit
- Reference docs for install, first-time setup, task patterns, project template structure, Space Lua pitfalls (expression-vs-statement, reserved `query` keyword, `net.proxyFetch` userdata)

**Commands:**

- `/sb-setup` - Verify CLI install + config; surface setup steps when anything is missing
- `/sb-tasks` - Pull open tasks owned by an `@name` (legacy `[assignee:]` as fallback)
- `/sb-new-project` - Scaffold a new project doc from `Library/Personal/Templates/Project`
- `/sb-search` - Dispatch a search, picking `zk` or `sb query` based on the kind
- `/sb-log` - Append an entry to today's Captain's Log
- `/sb-garden` - Run a serendipity gardening round over the space

**Skills:** `silverbullet-workflow` - Cam's conventions for the action jobs: starting a project from the template, pulling or handing off `@mention`-owned tasks, Captain's Log entries, the Mention Inbox, writing as Barbossa, sync conflicts, first-time CLI setup. Searching and Space Lua belong to `silverbullet`

`serendipity-gardening` - Cam's digital-gardening ritual: deal a wide random hand of notes from the Serendipity page's own pickers (or from the orphans nothing links to), hunt non-obvious connections between them, and propose the exact wikilinks. Writes an ephemeral scratch page per round and never edits content notes — Cam does the linking

**Version:** 0.10.0

## License

Provided as-is for personal and educational use.

## Contributing

This is a personal marketplace. Feel free to fork and adapt for your own use.
