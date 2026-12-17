---
description: Check that a Quire MCP server is connected and answering (or guide connecting one on a fresh machine); the qr CLI is optional
---

Smoke-test Cam's connection to Quire (https://quire.coder.cam). The plugins work through Quire's
MCP tools; the `qr` CLI is an optional extra. If a step fails, give the one fix for it.

## Steps

1. **Is a Quire MCP server connected?** Look at the tools in this session for Quire's set
   (`search`, `read_page`, `query`, `daily`, `daily_append`, `begin_session`, …) under any server
   prefix: `mcp__claude_ai_Quire_PKM__*` (the claude.ai connector "Quire PKM"),
   `mcp__quire__*` (added with `claude mcp add`), or an Enterprise connector's prefix.
   `claude mcp list` in a shell also lists configured servers and whether they connect.

   None? Add it for every project, then authenticate:

   ```bash
   claude mcp add --scope user --transport http quire https://quire.coder.cam/mcp
   ```

   then, in Claude Code, `/mcp` → `quire` → Authenticate (an OAuth sign-in to Quire in the
   browser). Restart the session if the tools don't appear. On claude.ai (or an Enterprise
   workspace), add `https://quire.coder.cam/mcp` as a custom connector instead; Claude Code picks
   up claude.ai connectors when signed in with the same account.

2. **Reads work?** Call the read tools once each:

   - `daily(last=1)`: the newest Captain's Log day
   - `list_pages(limit=1)`: one page
   - `query("select count(*) as pages from pages")`: the index answers

   A refusal that names a scope means the connection is read-only; a 401 or an auth error means
   re-authenticate (`/mcp`).

3. **Writes allowed?** Only if the session needs them: `begin_session("setup check")` returns a
   run id and writes nothing to the notes. A scope refusal means the token is read-only.

4. **Optional: `qr`.** Only if Cam wants the shell fallback: `qr version`, then
   `qr --format human server info`. Missing: `uv tool install --editable ~/git_local/quire-cli`
   (copy the checkout from warrig first if it isn't there:
   `rsync -a warrig:git_local/quire-cli ~/git_local/`), then `qr login https://quire.coder.cam`
   with an API token Cam issues in the Quire app (stdin or the hidden prompt, never on the
   command line). Nothing in these plugins requires it.

## Report format

```text
Quire MCP:  ✓ connected as "quire" (claude mcp add), 24 tools
Reads:      ✓ daily, list_pages, query answer (12,345 pages)
Writes:     ✓ begin_session gave a run id   (or: not checked)
qr CLI:     - not installed (optional)
```

Any `✗` line gets a one-line "fix this by …".
