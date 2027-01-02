"""List the placement and intact C termini of KIDINS220-family sequences in PANTHER 19.

From the repository root after fetching the PANTHER release:
    uv run python interpro/panther/PTHR24116/family.py
"""

import csv
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    family = "PTHR24116"
    tree = release.tree(family)
    if tree is None:
        raise ValueError(f"{family} is missing from the PANTHER release")
    sequences = release.sequences(family)
    output = Path(__file__).with_name("family.tsv")
    with output.open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(("accession", "organism", "gene_record", "leaf", "root_branch",
                         "subfamily", "length", "last_six_residues"))
        for node in tree.leaves_below(tree.root):
            identifier = tree.nodes[node].long_id
            species, gene, accession = identifier.split("|")
            sequence = sequences[identifier]
            branch = tree.lineage(node)[1]
            writer.writerow((accession.removeprefix("UniProtKB="), species, gene,
                             tree.ptn_of[node], tree.ptn_of[branch],
                             tree.subfamily_of[node], len(sequence), sequence[-6:]))

if __name__ == "__main__":
    main()
