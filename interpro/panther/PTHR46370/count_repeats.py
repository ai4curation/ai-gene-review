"""Report exact GPALPP positions and relaxed GPxLPP counts in each full PANTHER 19.0 family leaf sequence.

From the repository root, run with the PANTHER 19.0 release database installed.
Coordinates are one-based relative to each deposited sequence. The relaxed count allows any residue
at position three. Neither pattern tests functional equivalence.
"""
import csv
import re
import sys

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    family = "PTHR46370"
    tree = release.tree(family)
    sequences = release.sequences(family)
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["leaf", "organism", "accession", "length", "exact_copies", "starts", "GPxLPP_copies"])
    for node in tree.leaves_below(tree.root):
        leaf = tree.leaf(node)
        sequence = sequences[tree.nodes[node].long_id]
        starts = [str(hit.start() + 1) for hit in re.finditer("GPALPP", sequence)]
        relaxed_copies = len(re.findall("GP.LPP", sequence))
        writer.writerow([node, leaf.organism, leaf.accession, len(sequence), len(starts), ",".join(starts) or "-", relaxed_copies])


if __name__ == "__main__":
    main()
