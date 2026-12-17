---
documentation_type: reference
---

# Task patterns in Cam's space

How Cam structures tasks in Quire, what the query looks like, and what NOT to track as a task.

## Ownership: mentions, not assignee metadata

Ownership is an `@name` mention in the task line. `[assignee:: cam]` is legacy: still read, still
present on older tasks, never written. A mention lands in Cam's inbox (the open tasks that mention
him, which `/quire-inbox` shows and he reads); an assignee attribute only surfaces if someone runs a
query.

```markdown
- [ ] Confirm Meilisearch data dir is in borgmatic @cam #agent [author:: barbossa] [created:: 2026-10-11] [priority:: medium]
```

Put `@cam` after the task text and **before** the `#tags` and `[attributes]`.

### A task is only a work item if it carries an inline hashtag

Cam's space has two kinds of checkbox:

| Shape | Meaning |
|---|---|
| `- [ ] … #agent` / `#shared` / `#review` | a real work item: belongs in someone's inbox |
| `- [ ] …` with no hashtag | a **document-semantic** checkbox: a step in a plan, a rubric row. NOT work. |

**Quire indexes every checkbox**, and the inbox lists any open task that mentions the name, tagged or not. So the rule is
now yours to keep: only ever put a mention on a task that carries a channel tag. Adding `@cam` to
an untagged checkbox turns a document step into inbox spam. (This was done and reverted on
2026-10-11: 166 mentions added, 75 stripped again.)

A task's `tags` in the index are its own inline hashtags; `#tag` in the query language also matches
the page's tags.

### A signature on a task line is a mention

A log entry's signature, ` -- @barbossa` at the end of the line, is indexed as a mention. On a log
entry that is harmless; on a task line it puts the task in the signer's inbox as well. Credit task
authors with `[author:: barbossa]`, not a signature.

## Anatomy of a task

```markdown
- [ ] Add `192.168.1.88  quire.coder.cam` to `/etc/hosts` on Warrig … @cam #agent [author:: barbossa] [created:: 2026-09-04] [priority:: low]
- [/] Audit Windmill variables integrity @barbossa #agent [priority:: high]
- [x] Phase 6: hybrid embedding layer via Ollama @barbossa #agent [completed:: 2026-05-21]
```

Attributes are `[key:: value]` with a **double colon**. Bullets may be `-` or `*`.

States (Quire's task-state schema): `[ ]` open, `[/]` in progress, `[x]` done, `[-]` cancelled.
In queries use `category`: `to do`, `in progress`, `done` (cancelled counts as done). The
attributes in use:
`select key.key, count(*) from tasks, json_each(attributes) as key group by 1 order by 2 desc`.

Attributes (all optional):

- `[assignee:: cam]`: **legacy** owner field. Read it on old tasks; write a mention instead.
- `[author:: barbossa]`: who filed it, when that isn't the owner (older tasks say `claude-code`;
  don't write that)
- `[priority:: high|medium|low]`: sort key
- `[created:: YYYY-MM-DD]`, `[completed:: YYYY-MM-DD]`

## The correct query

Run it with the Quire MCP `query` tool. The quick view is the open tasks that mention NAME (the
old `qr inbox --to NAME`, in the quire skill's recipes). The canonical work-item query, used
by `/quire-tasks` and `/quire-inbox`, adds the legacy assignee, keeps tagged tasks only, and leaves out
`Library/` (templates hold example tasks). Bind the lower-case name as `:who`
(`params={"who": "cam"}`):

```sql
select page, text, attributes ->> 'priority' as priority, attributes ->> 'created' as created
from tasks
where category != 'done'
  and page not like 'Library/%'
  and json_array_length(tags) > 0
  and (exists (select 1 from json_each(mentions) where lower(value) = :who)
       or lower(attributes ->> 'assignee') = :who)
order by case lower(attributes ->> 'priority') when 'high' then 3 when 'medium' then 2 when 'low' then 1 else 0 end desc,
         created desc
limit 20
```

`mentions` holds names without the `@`. There is no `status` field; `category != 'done'` is the
open filter. On 2026-12-17 this returned 196 open work items for Cam (the mention-only inbox:
149 outside `Library/`, tagged or not). Without the MCP, `qr query --sql "…"` runs the same SQL
with the name inlined.

## Tasks vs bullets

A task implies **action** and an **owner**. A bullet is anything that doesn't satisfy both.

- ✅ Task: `- [ ] Confirm Meilisearch data dir is in borgmatic @cam #agent`: a specific action someone owns
- ❌ Not a task: `- Consider mxbai-embed-large after a week of use`: a consideration, not committed work
- ✅ Task: `- [ ] Bisect remaining plugins for readiness @barbossa #agent`: specific action, owned
- ❌ Not a task: `- The bridge wedge might be silversearch`: observation, not action

Don't promote considerations to tasks just because they're written down. Bullets are fine for
thinking; tasks are commitments.

## Handing work back to Cam

When an agent finishes work that needs a human step, it follows its Captain's Log entry with a task
for Cam, carrying the full context needed to act without re-reading the session. With the MCP,
`daily_append(text, task=True, run=…)` (same `run` as the log entry) and this `text`:

```text
Sign the 31 commits on branch `feat/edge-integration` in `~/git_local/quire-cli`, then merge to main @cam #agent [author:: barbossa] [created:: 2026-12-17] [priority:: medium]
```

Rules that keep these useful:

- **Say what, where, and how**: repo path, branch, commit, the exact command if there is one.
- **Re-checks annotate, they don't duplicate.** A later session that finds the task still open
  appends `**[barbossa YYYY-MM-DD re-check]** what changed` to the same line (`read_page`, then
  `edit_page` with the line as `old` and its `hash` as `base`).
- **Closing** flips `[ ]` → `[x]`, appends `**[who YYYY-MM-DD]** Done: how` and `[completed:: YYYY-MM-DD]`.
- The `@cam` mention is what makes it Cam's: it shows in his inbox until the task is done.

### The unsigned-commit handoff

Agents can't sign commits: Cam's GPG key needs a passphrase from KeePassXC, which a
non-interactive session can't supply (`gpg: signing failed: No pinentry`). So agents commit
**unsigned on a feature branch** (never on `main`) and file a task like the one above. Cam's
quickest resolution, especially when a branch has grown merges from parallel agents, is to squash
it into one signed commit on top of `main`:

```bash
git switch -c feat/x-signed origin/main
git merge --squash feat/x && git commit -S
```

Verify with `git log --format='%h %G? %s'` (`G` = good signature) before pushing.

## See also

- The companion `quire` skill: the index views and more SQL recipes
- `/quire-tasks`: runs the canonical query and renders the result
