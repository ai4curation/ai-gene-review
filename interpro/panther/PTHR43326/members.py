"""Report the PANTHER 19.0 MetRS clades and alignment coverage of each protein."""
import csv
import sys

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    family = "PTHR43326"
    release = PantherRelease()
    tree = release.tree(family)
    alignment = release.alignment(family)
    sequences = release.sequences(family)
    human = tree.find_leaf("UniProtKB:Q96GW9")
    columns = [i for i, aa in enumerate(alignment[human]) if aa.isalpha()]
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(("accession", "species", "gene_id", "subfamily", "leaf", "aa",
                  "aligned_human_positions", "human_positions", "lineage"))
    for node in sorted(alignment, key=lambda n: tree.leaf(n).accession):
        leaf = tree.leaf(node)
        lineage = [tree.ptn_of[n] for n in tree.lineage(node)]
        aligned = sum(alignment[node][i].isalpha() for i in columns)
        out.writerow((leaf.accession, leaf.organism, leaf.gene_id, tree.subfamily_of[node],
                      tree.ptn_of[node], len(sequences[tree.nodes[node].long_id]),
                      aligned, len(columns), "|".join(lineage)))


if __name__ == "__main__":
    main()
