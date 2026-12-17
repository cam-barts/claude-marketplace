---
description: Create a new project doc in Quire from the Project template (Library/Templates/Project), via the Quire MCP
argument-hint: <name> [summary]
---

Create a new project doc at `Projects/<Name>` in Cam's Quire space from his Project template.
Always from the template, never a blank page. Uses the Quire MCP tools (whichever Quire server is
connected; none: run `/quire-setup`).

## Arguments

- `name` (required): project name in title case, e.g. "Karakeep Capture Time Rewriting". Becomes
  the page name.
- `summary` (optional): a line or paragraph for `# Project Description`. Without it, leave the
  section empty for Cam.

## Steps

1. **Read the template** so you know what the page will get (it changes):
   `read_page("Library/Templates/Project.md")` (`templates()` lists every template). Its own
   frontmatter (`tags: meta/template/page`) is dropped; the page gets the second block
   (`tags: project`, `state: todo`) and the sections. `{{cursor}}` disappears.

2. **Open a run and create the page.** A refusal because the page exists means stop and tell Cam;
   never overwrite it.

   ```text
   begin_session("New project: <Name>")                      → run
   create_page("Projects/<Name>.md", template="Library/Templates/Project.md", run=run)
   ```

3. **Fill the description**, if a summary was given: `read_page("Projects/<Name>.md")` for the
   `hash`, then

   ```text
   edit_page("Projects/<Name>.md", old="# Project Description\n",
             new="# Project Description\n\n<summary>\n", base=<hash>, run=run)
   ```

   `outcome: "stale"` means the page changed since: redo the edit on the text it returns.
   Keep `state: todo` until Cam actually starts; don't pre-set `doing`.

4. **Surface the link:**

   ```text
   Created [[Projects/<Name>]] from the Project template.
   Open: https://quire.coder.cam/Projects/<Name with spaces as %20>
   ```

## Template guidance to share with the user

When you scaffold, remind Cam briefly:

- Sections are starting places, not handcuffs. Adapt.
- `### Intermediate Packets` stays empty by default: only fill it if there's reusable output with
  value outside this project.
- Open questions should shrink over time into dated decisions ("locked YYYY-MM-DD").
- Frontmatter `state` walks `todo` → `doing` → `done`.

Full guide: [`project_template.md`](../skills/quire-workflow/references/project_template.md).

## Without the MCP

`qr page create "Projects/$NAME" --template Project` (exit 5: exists), then
`qr page edit "Projects/$NAME" --old … --new …`.
