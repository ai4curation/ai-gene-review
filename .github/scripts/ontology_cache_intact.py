"""Check that oaklib's SQLite databases are whole before they are cached.

The week's cache holds one entry, written by the first run that resolves
anything, and no later run that week replaces it. A run that dies partway
through a download would otherwise store a truncated database that every
later run of the week reuses, with no fallback key to escape to, so this
runs before the save and refuses a set that is not whole.

Truncation is the failure mode to catch: a half-written or half-decompressed
database is shorter than its own page table says it should be, which costs
nothing to test. A database of no pages or no schema is rejected too, since
SQLite reads a zero-length file as a valid empty database and would otherwise
report it as whole.

Two limits. A database corrupted in some way other than being short still
passes. A page scan would catch that, but it is no substitute for the guards
above: `pragma quick_check` and `pragma integrity_check` both answer ok on a
zero-length file, since there are no pages to scan, so a scan belongs beside
this check rather than in place of it.

And the size test relies on the header holding a page count: SQLite uses the
in-header count only while it is non-zero and the change counter at offset 24
matches the version-valid-for number at offset 92, and otherwise derives the
count from the file's length, which makes the comparison an identity. Both
hold for the builds oaklib downloads, where truncation leaves those header
fields alone.

Whole is not complete: each database found is checked, never that the set holds
every ontology the week will need. A run that fetched GO and died before CHEBI
leaves one whole go.db and passes, and the week's entry then lacks CHEBI, which
is the repeated-resolve cost the workflow comment already prices.

Exits 0 when every database is whole, 1 otherwise, naming what was wrong on
stderr.
"""

from __future__ import annotations

import os
import sqlite3
import sys
from pathlib import Path


def fault(path: Path) -> str | None:
    """Return why this database is not whole, or None when it is."""
    try:
        con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    except sqlite3.Error as exc:
        return f"cannot be opened ({exc})"
    try:
        pages = con.execute("pragma page_count").fetchone()[0]
        page_size = con.execute("pragma page_size").fetchone()[0]
        tables = con.execute("select count(*) from sqlite_master").fetchone()[0]
    except sqlite3.Error as exc:
        return f"cannot be read ({exc})"
    finally:
        con.close()
    if not pages:
        return "is an empty database of 0 pages"
    if not tables:
        return "holds no schema"
    expected = pages * page_size
    actual = path.stat().st_size
    if expected != actual:
        return f"holds {actual} bytes where its page table needs {expected}"
    return None


def main(argv: list[str]) -> int:
    # The workflow passes the path it just counted, so the two cannot drift apart.
    # The default is for running this by hand.
    root = Path(argv[1] if len(argv) > 1 else os.path.expanduser("~/.data/oaklib"))
    # rglob, not glob: the workflow counts with `find`, which descends, so a
    # database in a subdirectory must be counted here too. Were it counted there
    # and missed here, this would report none and refuse every cold resolve.
    databases = sorted(root.rglob("*.db"))
    if not databases:
        print(f"no databases under {root}", file=sys.stderr)
        return 1
    # Relative to the root, not just the basename: the search is recursive, so
    # two bad databases could share a name in different subdirectories.
    faults = [
        f"{path.relative_to(root)} {reason}"
        for path in databases
        if (reason := fault(path))
    ]
    if faults:
        print("; ".join(faults), file=sys.stderr)
        return 1
    print(f"{len(databases)} database(s) whole")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
