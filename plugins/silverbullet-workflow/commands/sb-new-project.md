---
description: Create a new project doc in Quire from Library/Templates/Project (qr page create --template Project)
argument-hint: <name> [summary]
---

Create a new project doc at `Projects/<Name>` in Cam's Quire space from his Project template.
Always from the template, never a blank page.

## Arguments

- `name` (required): project name in title case, e.g. "Karakeep Capture Time Rewriting". Becomes
  the page name.
- `summary` (optional): a line or paragraph for `# Project Description`. Without it, leave the
  section empty for Cam.

## Steps

1. **Read the template** so you know what the page will get (it changes):

   ```bash
   qr page read "Library/Templates/Project"
   ```

   Its own frontmatter (`tags: meta/template/page`) is dropped on render; the page gets the second
   block (`tags: project`, `state: todo`) and the sections. `{{cursor}}` disappears.

2. **Create the page.** Exit `5` means a page with that name exists: stop and tell Cam, never
   overwrite it.

   ```bash
   NAME="$1"
   qr page create "Projects/$NAME" --template Project
   ```

3. **Fill the description**, if a summary was given (a strict edit: exit 5 means the page changed
   since creation; re-read and retry):

   ```bash
   qr page edit "Projects/$NAME" --old $'# Project Description\n' --new $'# Project Description\n\n'"$SUMMARY"$'\n'
   ```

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

Full guide: [`project_template.md`](../skills/silverbullet-workflow/references/project_template.md).
