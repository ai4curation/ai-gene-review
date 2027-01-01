"""Print PANTHER 19.0 CYYR1 leaf features relative to UniProt Q96J86."""
import csv
import re
import sys

from Bio.Align import PairwiseAligner, substitution_matrices
from ai_gene_review.etl.panther_release import PantherRelease


def main():
    family = "PTHR38490"
    release = PantherRelease()
    sequences = release.sequences(family)
    tree = release.tree(family)
    reference = next(seq for name, seq in sequences.items() if name.endswith("=Q96J86"))
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["leaf", "taxon", "accession", "subfamily", "length",
                     "segment_aligned_to_Q96J86_62_82", "downstream_PPxY_one_based"])
    for leaf in tree.leaves_below(tree.root):
        name = tree.nodes[leaf].long_id
        sequence = sequences[name]
        positions = aligner.align(reference, sequence)[0].indices
        segment = positions[1, (positions[0] >= 61) & (positions[0] <= 81)]
        residues = "".join(sequence[i] if i >= 0 else "-" for i in segment)
        after_helix = max(i for i in segment if i >= 0) + 1
        motifs = [f"{m.start() + after_helix + 1}:{m.group()}"
                  for m in re.finditer("PP.Y", sequence[after_helix:])]
        writer.writerow([leaf, name.split("|")[0], name.split("UniProtKB=")[1],
                         tree.subfamily_of[leaf], len(sequence), residues, ",".join(motifs) or "none"])


if __name__ == "__main__":
    main()
