"""Extract PTHR42808 leaf, node and subfamily identifiers from the PANTHER 19 release.

From the repository root, run python interpro/panther/PTHR42808/extract_members.py
after building .cache/panther_release/PANTHER19.0.sqlite with just fetch-panther-release.
"""
import csv
from pathlib import Path
import sqlite3
import zlib

FAMILY = "PTHR42808"
RELEASE = "file:.cache/panther_release/PANTHER19.0.sqlite?mode=ro"


def main():
    with sqlite3.connect(RELEASE, uri=True) as database:
        tree_blob, = database.execute(
            "SELECT tree FROM family WHERE family = ?", (FAMILY,)
        ).fetchone()
        nodes = {
            an: (ptn, subfamily)
            for an, ptn, subfamily in database.execute(
                "SELECT an, ptn, subfamily FROM node WHERE family = ?", (FAMILY,)
            )
        }
        leaves = database.execute(
            "SELECT accession, an FROM leaf WHERE family = ?", (FAMILY,)
        ).fetchall()
    organisms = {}
    for line in zlib.decompress(tree_blob).decode().splitlines():
        if line.startswith("AN") and "|UniProtKB=" in line:
            node, identifiers = line.split(":", 1)
            organisms[node] = identifiers.split("|", 1)[0]
    output = Path(__file__).with_name(f"{FAMILY}-leaves.tsv")
    with output.open("w", newline="") as table:
        writer = csv.writer(table, delimiter="\t", lineterminator="\n")
        writer.writerow(("accession", "organism", "node", "subfamily"))
        for accession, an in sorted(leaves):
            writer.writerow((accession, organisms[an], *nodes[an]))


if __name__ == "__main__":
    main()
