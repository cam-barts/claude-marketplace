# zk recipes, in qr

`zk` is gone with SilverBullet; `qr list` is the zk list replacement and takes the same filters.
`qr list --help` is the source of truth. The full mapping, one tested row per old zk/sb call, is
`~/git_local/quire-cli/docs/zk-mapping.md`.

Page arguments take the path with or without `.md`. `list`, `links`, `graph`, `tags` and `grep`
leave out `Library/` unless `--include-library` (or a prefix under it). There is no index to
rebuild: the server indexes every write.

## Searching notes

```bash
qr list --match "deliberate practice"          # full-text, words ANDed, inflections match
qr list --match "tesla OR edison"
qr list --match "NOT journal"
qr list --match "title: mastery"
qr list --match '"Confirmation Bias"'          # a phrase
qr grep '^## .+' --files-only                  # regex (Rust syntax) over current text
qr list Readwise/                              # scope to a folder
qr search "deliberate practice" --limit 50     # ranked hits with snippets
```

`--match` and `qr search` give 20 hits unless `--limit` asks for more (up to 500); a note on stderr
says when a search was capped, and `qr list Z/ --match X` filters those hits, so a folder can come
back short. Exhaustive text matching is `qr grep`.

## Output

```bash
qr list --format-string oneline --limit 10     # title  path
qr --format json list --limit 5                # json is the default off a TTY
qr list --format-string "{{title}}" --limit 5  # path, title, folder, modified, created, words, inlinks, outlinks, tags
```

## Tags

```bash
qr tags                                  # every tag with counts (--prefix narrows)
qr list --tag bias
qr list --tag "bias, fallacy"            # AND
qr list --tag "bias OR fallacy"          # OR
qr list --tag "NOT done"
qr list --tag readwise/books             # --tag readwise also matches its children
qr list --tag "year/201*"
qr list --tagless
qr describe bias                         # frontmatter fields seen on pages with that tag
```

## Link analysis

```bash
qr list --link-to Readwise/Mastery                       # who links to it (or: qr links Readwise/Mastery)
qr list --linked-by Readwise/Mastery                     # what it links to (or: qr links Readwise/Mastery --from)
qr list --link-to "Persuasion Techniques/Confirmation Bias" --recursive
qr list --linked-by Z/Apprenticeship --max-distance 2
qr list --orphan                                         # no incoming links
qr list --missing-backlink                               # A→B exists but B→A doesn't
qr list --related "Persuasion Techniques/Confirmation Bias"                  # two links away, not linked directly
qr links --unresolved                                    # every link to a missing page
```

## Mentions (unlinked references)

```bash
qr list --mentioned-by Readwise/Mastery                  # pages whose title it names without linking
qr list --mention "Persuasion Techniques/Confirmation Bias"                  # pages naming its title without linking
qr list --mention "Persuasion Techniques/Confirmation Bias" --no-link-to "Persuasion Techniques/Confirmation Bias"
```

## Graph

```bash
qr graph Readwise/Mastery [--hops 2]     # {nodes, links}; links carry source/target as paths
qr graph --tag bias
qr graph Z/                              # a folder ends in /
```

## Dates and sorting

DATE: `YYYY-MM-DD`, `Nd`, `today`, `yesterday`, a weekday, `last monday`, `last week`, `last month`.

```bash
qr list --created-after "last monday"    # frontmatter created
qr list --modified-after 2025-01-01
qr list --sort modified-                 # - is descending
qr list --sort title
qr list --sort word-count-
```

## Compound recipes

```bash
qr list Z/ --orphan
qr list --mention Readwise/Mastery --no-link-to Readwise/Mastery
qr list --tag "bias OR fallacy" --modified-after "last month" --sort modified-
qr list Readwise/ --tag readwise/articles --modified-after "last monday"
```

When a filter can't say it, `qr query` (the query language) or `qr query --sql` can:
`qr query 'from pages where inlinks <= 1 and path startsWith "Z/" random 10 select path, inlinks'`.
