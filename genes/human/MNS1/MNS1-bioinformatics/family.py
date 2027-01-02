"""Relate assayed proteins to the two PAINT gains using the PANTHER 19.0 alignment."""
import csv
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease

HERE = Path(__file__).resolve().parent
FAMILY = "PTHR19265"
PROTEINS = ("Q8NEH6", "Q61884", "Q6PBA8", "Q2KIQ2", "A9VCM6", "A0A2K3CRG7")


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    rows = release.alignment(FAMILY)
    human = tree.find_leaf("UniProtKB:Q8NEH6")
    with (HERE / "family.tsv").open("w") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(("accession", "organism", "leaf", "subfamily", "human_MRCA",
                         "paired_match_columns", "identical_residues"))
        for accession in PROTEINS:
            node = tree.find_leaf("UniProtKB:" + accession)
            pairs = [(a, b) for a, b in zip(rows[human], rows[node], strict=True)
                     if a not in "-." and b not in "-."]
            writer.writerow((accession, tree.leaf(node).organism, tree.ptn_of[node],
                             tree.subfamily_of[node], tree.ptn_of[tree.mrca(human, node)],
                             len(pairs), sum(a == b for a, b in pairs)))


if __name__ == "__main__":
    main()
