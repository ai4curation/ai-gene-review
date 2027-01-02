"""Print the PANTHER 19.0 PTHR13815 leaf table from the repository root."""
import csv
import sys

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    family = "PTHR13815"
    release = PantherRelease()
    tree = release.tree(family)
    native = release.sequences(family)
    aligned = release.alignment(family)
    print('# PANTHER 19.0. For each LEAF (an, node) in PantherRelease().tree("PTHR13815").nodes.items(), '
          'join node.long_id to PantherRelease().sequences("PTHR13815"); take the first 12 native amino acids. '
          'Alignment column 4 (1-based) is the human Trp3 column in PantherRelease().alignment("PTHR13815")[an]. '
          'Gaps do not establish loss.')
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["leaf", "long_id", "subfamily", "native_1_to_12", "human_W3_alignment_column_4"])
    for node_id, node in tree.nodes.items():
        if node.event == "LEAF":
            writer.writerow([tree.ptn_of[node_id], node.long_id, tree.subfamily_of[node_id],
                             native[node.long_id][:12], aligned[node_id][3]])


if __name__ == "__main__":
    main()
