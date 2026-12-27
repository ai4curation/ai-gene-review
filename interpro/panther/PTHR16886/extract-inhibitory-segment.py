"""Print PTHR16886 residues aligned to the human ATGL-binding deletion (PMID:29256392).

Run from the repository root after fetching the PANTHER 19.0 phylogeny.
"""

import sqlite3
import zlib
from io import StringIO

from Bio import SeqIO


def main():
    family = "PTHR16886"
    database = "file:.cache/panther_release/PANTHER19.0.sqlite?mode=ro"
    with sqlite3.connect(database, uri=True) as connection:
        msa, = connection.execute("SELECT msa FROM family WHERE family = ?", (family,)).fetchone()
        leaves = connection.execute(
            "SELECT leaf.accession, leaf.an, node.ptn FROM leaf JOIN node USING (family, an) "
            "WHERE family = ? ORDER BY leaf.accession", (family,)
        ).fetchall()
    aligned = SeqIO.to_dict(SeqIO.parse(StringIO(zlib.decompress(msa).decode()), "fasta"))
    human = next(an for accession, an, _ in leaves if accession == "Q9Y5L2")
    columns = [i for i, aa in enumerate(aligned[human].seq) if aa != "-"][6:11]
    print("accession", "leaf", "human_equivalent_7_11", sep="\t")
    for accession, an, node in leaves:
        motif = "".join(aligned[an].seq[i] for i in columns)
        print(accession, node, motif, sep="\t")


if __name__ == "__main__":
    main()
