"""Check that oaklib's SQLite databases are whole before they are cached.

The week's cache holds one entry, written by the first run that resolves
anything, and no later run that week replaces it. A run that dies partway
through a download would otherwise store a truncated database that every
later run of the week reuses, with no fallback key to escape to, so this
runs before the save and refuses a set that is not whole.

Truncation is the failure mode to catch: a half-written or half-decompressed
database is shorter than its own page table says it should be, which costs
nothing to test. Exits 0 when every database is whole, 1 otherwise, naming
what was wrong on stderr.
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
        con.execute("select count(*) from sqlite_master").fetchone()
    except sqlite3.Error as exc:
        return f"cannot be read ({exc})"
    finally:
        con.close()
    expected = pages * page_size
    actual = path.stat().st_size
    if expected != actual:
        return f"holds {actual} bytes where its page table needs {expected}"
    return None


def main(argv: list[str]) -> int:
    root = Path(argv[1] if len(argv) > 1 else os.path.expanduser("~/.data/oaklib"))
    databases = sorted(root.glob("*.db"))
    if not databases:
        print(f"no databases under {root}", file=sys.stderr)
        return 1
    faults = [f"{path.name} {reason}" for path in databases if (reason := fault(path))]
    if faults:
        print("; ".join(faults), file=sys.stderr)
        return 1
    print(f"{len(databases)} database(s) whole")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
