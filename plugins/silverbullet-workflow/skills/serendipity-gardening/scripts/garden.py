#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["cyclopts"]
# ///
"""Mechanical helpers for a serendipity gardening round, over Quire's `qr` CLI (read-only).

    uv run garden.py deal                          # page:24 bias:4 concept:3
    uv run garden.py deal --picker fallacy:3 --picker articles:2 --picker page:20
    uv run garden.py orphans --max-inbound 0 --count 14
    uv run garden.py check "Chauffeur Knowledge" "Z/Decision Matrix"

`deal` runs the Serendipity page's pickers as Quire queries (`random N`), drops pages that are
records rather than notes, dedupes, and stops loudly if a query fails. `orphans` draws from
pages with at most N inbound links (Quire's resolved `inlinks`). `check` finds existing pages
by name anywhere in the space, since a concept's folder can't be guessed from its name.
"""

import json
import subprocess
import sys

import cyclopts

app = cyclopts.App()

# serendipity.randomPage()'s exclusions on the Serendipity page...
NOT_NOTES = ["Library/", "_plug/", "Readwise/", "Persuasion Techniques/"]
NOT_NAMED = ["CONFIG.md", "index.md", "Serendipity.md"]
# ...plus records, not notes: they burn draw slots. Still valid link *targets*.
RECORDS = ["Jira/", "Journals/", "Barbossa/Captains Log/", "Transcripts/", "Scratch/",
           "AI Generated/Serendipity/", "AI Generated/Duet/"]

# The Serendipity page's pickers, as `where` clauses.
PICKERS = {
    "page": " and ".join(f'not path startsWith "{p}"' for p in NOT_NOTES)
    + " and path not in (" + ", ".join(f'"{n}"' for n in NOT_NAMED) + ")",
    "bias": "#bias",
    "concept": '#concept and path startsWith "Persuasion Techniques/"',
    "fallacy": "#fallacy",
    "propaganda": "#propaganda",
    "rhetoric": "#rhetoric",
    "articles": '#readwise/articles and path startsWith "Readwise/"',
    "books": '#readwise/books and path startsWith "Readwise/"',
}
DEFAULT = ["page:24", "bias:4", "concept:3"]
SKIP = " and ".join(f'not path startsWith "{p}"' for p in RECORDS)


def q(s: str) -> str:
    """A query-language string literal."""
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def run(query: str) -> list[list]:
    out = subprocess.run(["qr", "--no-input", "--format", "json", "query", query],
                         capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"qr query failed (exit {out.returncode}): {out.stderr.strip()}\nquery: {query}")
    return json.loads(out.stdout)["rows"]


def picker_query(spec: str) -> str:
    name, _, n = spec.partition(":")
    if name not in PICKERS:
        sys.exit(f"unknown picker {name!r}; pickers: {', '.join(PICKERS)}")
    return f"from pages where ({PICKERS[name]}) and {SKIP} random {int(n or 1)} select path"


def page(path: str) -> str:
    return path.removesuffix(".md")


@app.command
def deal(*, picker: list[str] | None = None):
    """Draw from the pickers (NAME[:N]); print the surviving page names, one per line."""
    names = {page(r[0]) for spec in (picker or DEFAULT) for r in run(picker_query(spec))}
    for name in sorted(names):
        print(name)


@app.command
def orphans(*, max_inbound: int = 1, count: int = 14):
    """Pages with at most MAX_INBOUND inbound links, thinnest first: 'inlinks<TAB>page'."""
    rows = run(f"from pages where inlinks <= {max_inbound} and ({PICKERS['page']}) and {SKIP} "
               f"random {count} select path, inlinks")
    for path, n in sorted(rows, key=lambda r: r[1]):
        print(f"{n}\t{page(path)}")


@app.command
def check(*names: str):
    """Print each link target with up to 3 pages whose name contains it, or ASPIRING."""
    for n in names:
        stem = n.split("|")[0].rsplit("/", 1)[-1]
        hits = [page(r[0]) for r in run(f"from pages where name contains {q(stem)} limit 3 select path")]
        print(f"{n:<34} {' | '.join(hits) or 'ASPIRING'}")


if __name__ == "__main__":
    assert q('a"b\\c') == '"a\\"b\\\\c"'
    assert picker_query("bias:4").startswith("from pages where (#bias) and not path startsWith")
    assert picker_query("page").endswith("random 1 select path")
    app()
