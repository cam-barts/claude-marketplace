---
description: Verify the qr (Quire) CLI is installed, configured and reaching quire.coder.cam, or guide first-time setup on a fresh machine
---

Smoke-test the `qr` CLI that talks to Cam's Quire server (https://quire.coder.cam; it replaced
SilverBullet, so there is no `sb`, `zk`, local space or sync to set up any more). If a step fails,
give the one fix for it.

## Steps

1. **Installed?**

   ```bash
   qr version            # {"version": "0.1.0"}
   ```

   Missing: install from Cam's checkout (an editable `uv` tool install, so `git pull` there
   upgrades it; `qr upgrade --check` says so):

   ```bash
   uv tool install --editable ~/git_local/quire-cli      # add ".[keyring]" for OS-keyring tokens
   ```

   The checkout has no git remote (checked 2026-12-17). On another machine, copy it from warrig
   first: `rsync -a warrig:git_local/quire-cli ~/git_local/`.

2. **Configured?**

   ```bash
   qr --format human config show
   ```

   Needs `url` = `https://quire.coder.cam` and a token, each with its source (profile file,
   `QUIRE_URL` / `QUIRE_TOKEN`, or `--token`). Config lives in `~/.config/quire-cli/config.toml`
   (mode 0600). Missing: log in; the token comes from Cam (an API token issued in the Quire app),
   read from stdin or a hidden prompt, never put on the command line:

   ```bash
   qr login https://quire.coder.cam
   ```

3. **Reachable, and as whom?**

   ```bash
   qr server ping                       # latency; non-zero exit means unreachable
   qr --format human server info        # version, features, token name and scope
   ```

   Exit `3` is auth (a wrong or revoked token: `qr login` again). A command that says "this needs
   a newer Quire server" means the server lacks a feature the CLI wants.

4. **Reads work?**

   ```bash
   qr --format human list --limit 1
   qr --format human daily -n 1
   ```

## Report format

```text
qr CLI:       ✓ 0.1.0 (editable install from ~/git_local/quire-cli)
Config:       ✓ url https://quire.coder.cam, token from file
Server:       ✓ ping 40 ms, Quire 0.1.0, token "Cam" (admin)
Reads:        ✓ list and daily answer
```

Any `✗` line gets a one-line "fix this by …".
