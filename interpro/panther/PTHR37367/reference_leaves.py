"""Print PANTHER 19.0 alignment columns corresponding to the annotated human TM helix."""
import csv
import sqlite3
import sys
import zlib
from pathlib import Path


def reference_leaves(database):
    with sqlite3.connect(database.resolve().as_uri() + "?mode=ro", uri=True) as connection:
        tree, msa = connection.execute(
            "SELECT tree, msa FROM family WHERE family = ?", ("PTHR37367",)
        ).fetchone()
    sequences = {}
    for record in zlib.decompress(msa).decode().split(">")[1:]:
        name, *lines = record.splitlines()
        sequences[name] = "".join(lines)
    leaves = []
    for line in zlib.decompress(tree).decode().splitlines()[1:]:
        if line.strip():
            node, identifiers = line.rstrip(";").split(":", 1)
            species, gene, protein = identifiers.split("|")
            leaves.append((node, species, gene, protein.removeprefix("UniProtKB=")))
    reference = next(sequences[node] for node, _, _, acc in leaves if acc == "Q8WVX3")
    residues = [column for column, residue in enumerate(reference) if residue != "-"]
    # Q8WVX3, sequence version 2, FT TRANSMEM 45..65 (one-based, inclusive).
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("node", "species", "gene", "UniProtKB", "human_TM45_65_columns"))
    for node, species, gene, accession in leaves:
        window = "".join(sequences[node][column] for column in residues[44:65])
        writer.writerow((node, species, gene, accession, window))


if __name__ == "__main__":
    reference_leaves(Path(sys.argv[1]))
