"""Compare PANTHER 19.0 CUE domain sequences with human CUEDC1 (Q9NWM3)."""
import csv
import sys

from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    family = "PTHR13467"
    tree = release.tree(family)
    sequences = release.sequences(family)
    human = next(seq for name, seq in sequences.items() if name.endswith("=Q9NWM3"))
    aligner = PairwiseAligner(mode="local", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(["leaf", "species", "accession", "subfamily", "aligned_to_human_46_89",
                  "at_human_MFP57_59", "at_human_LL84_85"])
    for node in tree.leaves_below(tree.root):
        name = tree.nodes[node].long_id
        seq = sequences[name]
        alignment = aligner.align(human[45:89], seq)[0]
        domain = ["-"] * 44
        for ref_pos, seq_pos in alignment.indices.T:
            if ref_pos >= 0 and seq_pos >= 0:
                domain[ref_pos] = seq[seq_pos]
        aligned = "".join(domain)
        out.writerow([node, name.split("|")[0], name.split("UniProtKB=")[1],
                      tree.subfamily_of[node], aligned, aligned[11:14], aligned[38:40]])


if __name__ == "__main__":
    main()
