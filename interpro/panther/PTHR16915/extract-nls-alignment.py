"""Write the IER3 NLS window from the PANTHER 19.0 family alignment.

Run from the repository root after fetching the release SQLite cache.
"""
import csv
from pathlib import Path
import sqlite3
import zlib

FAMILY = "PTHR16915"
CACHE = Path(".cache/panther_release/PANTHER19.0.sqlite")
OUTPUT = Path(__file__).with_name(f"{FAMILY}-nls-alignment.tsv")


def fasta(blob):
    records = {}
    for record in zlib.decompress(blob).decode().split(">"):
        if record:
            header, *lines = record.splitlines()
            records[header] = "".join(lines)
    return records


def main():
    with sqlite3.connect(f"file:{CACHE}?mode=ro", uri=True) as database:
        sequences, alignment = database.execute(
            "SELECT sequences, msa FROM family WHERE family = ?", (FAMILY,)
        ).fetchone()
        members = database.execute(
            "SELECT leaf.accession, node.ptn, leaf.an FROM leaf JOIN node "
            "ON leaf.family = node.family AND leaf.an = node.an "
            "WHERE leaf.family = ? ORDER BY CAST(substr(leaf.an, 3) AS INTEGER)",
            (FAMILY,),
        ).fetchall()
    sequences = fasta(sequences)
    alignment = fasta(alignment)
    organism = {h.split("=")[-1]: h.split("|")[0] for h in sequences}
    human = next(h for h in sequences if h.endswith("=P46695"))
    human_an = next(an for accession, _, an in members if accession == "P46695")
    window = "GHRKRSRR"
    assert sequences[human].index(window) + 4 == 60
    start = alignment[human_an].index(window)
    with OUTPUT.open("w") as stream:
        stream.write("# PANTHER 19.0 PTHR16915. Human IER3 K60 and R63 correspond "
                     "to offsets 3 and 6 in the aligned human GHRKRSRR window.\n")
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["accession", "organism", "leaf", "aligned_window",
                         "human_K60_column", "human_R63_column"])
        for accession, ptn, an in members:
            segment = alignment[an][start:start + len(window)]
            writer.writerow([accession, organism[accession], ptn, segment,
                             segment[3], segment[6]])


if __name__ == "__main__":
    main()
