# Cam's Claude Code Marketplace

Personal plugins for working with Cam's notes from Claude Code. The notes moved from SilverBullet to
Quire (https://quire.coder.cam) in December 2026; the plugins kept their names and now use the `qr` CLI.

## Installation

```bash
/plugin install cam-marketplace@github:cam-barts/claude-marketplace
```

Or install individual plugins:

```text
/plugin install silverbullet@cam-marketplace
/plugin install silverbullet-workflow@cam-marketplace
```

## Plugins

### silverbullet

Reference skill for Cam's notes in Quire: which `qr` command for which job, the zk → qr recipes,
the query language and SQL, writes without a sync step (strict edits, `Library/` proposals), mentions
versus signatures. Highly personal.

**Skill:** `silverbullet`: triggers on Quire, `qr`, SilverBullet, wikilinks, backlinks, or the
user's notes/wiki/knowledge base.

**Version:** 0.5.0

---

### silverbullet-workflow

Action-oriented companion to `silverbullet`: Cam's conventions for starting projects from the
template, pulling and handing off `@mention`-owned tasks, signed Captain's Log entries on the shared
day page, searching, gardening, and setting up `qr` on a fresh machine.

**Commands:**

- `/sb-setup`: verify `qr` is installed, configured and reaching the server
- `/sb-tasks`: open work items owned by an `@name` (legacy `[assignee::]` as fallback)
- `/sb-inbox`: what's waiting for someone (`qr inbox` plus legacy-assigned tasks)
- `/sb-new-project`: a new project doc from `Library/Templates/Project`
- `/sb-search`: search, picking `qr search`, `qr grep`, `qr list` or `qr query`
- `/sb-log`: a signed entry on today's Captain's Log
- `/sb-garden`: a serendipity gardening round

**Skills:** `silverbullet-workflow` (the action jobs) and `serendipity-gardening` (deal random
notes, hunt non-obvious connections, propose exact wikilinks on an ephemeral scratch page; never
edits content notes).

**Version:** 0.9.0

## License

Provided as-is for personal and educational use.

## Contributing

This is a personal marketplace. Feel free to fork and adapt for your own use.
