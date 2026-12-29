"""Render the two S. cerevisiae leaf mappings from the PANTHER 19.0 release."""
import sqlite3
from pathlib import Path

FAMILY = "PTHR43435"
GENES = {"P53583": "Mpa43", "Q04585": "Ydr109c"}
DATABASE = Path(__file__).resolve().parents[4] / ".cache/panther_release/PANTHER19.0.sqlite"


def main():
    with sqlite3.connect(f"{DATABASE.as_uri()}?mode=ro", uri=True) as db:
        release, = db.execute("SELECT value FROM meta WHERE key = 'release'").fetchone()
        if release != "19.0":
            raise ValueError(f"Expected PANTHER 19.0, found {release}")
        rows = db.execute(
            """SELECT l.accession, n.an, n.ptn, n.subfamily
               FROM leaf AS l JOIN node AS n USING (family, an)
               WHERE l.family = ? AND l.accession IN (?, ?)
               ORDER BY n.an""",
            (FAMILY, *GENES),
        ).fetchall()
    if len(rows) != len(GENES) or {row[0] for row in rows} != set(GENES):
        raise ValueError(f"Expected one leaf for each yeast accession, found {rows!r}")

    print("# Yeast leaves in PTHR43435\n")
    print("PANTHER 19.0 assigns the following nodes to the two budding yeast paralogs.\n")
    for accession, an, ptn, subfamily in rows:
        print(f"- {GENES[accession]} ({accession}) maps to {an}, {ptn}, in {subfamily}.")
    print("\nThe lookup joins the release leaf and node tables on family and AN identifier.")
    print("From this directory, run `python3 yeast_leaves.py > RESULTS.md`")
    print("after preparing the PANTHER 19.0 database with `just fetch-panther-release`.")


if __name__ == "__main__":
    main()
