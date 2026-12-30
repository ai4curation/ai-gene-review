"""Map the human PC-esterase GDS serine and SPYH histidine onto PANTHER 19.0 leaves."""
import csv
import sys

from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    family = "PTHR14776"
    tree = release.tree(family)
    sequences = release.sequences(family)
    human = next(seq for name, seq in sequences.items() if name.endswith("=A4D0V7"))
    assert human[774:777] == "GDS" and human[998:1002] == "SPYH"
    aligner = PairwiseAligner(
        mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10, extend_gap_score=-0.5,
    )
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["leaf", "species", "accession", "subfamily", "length",
                     "aligned_to_human_S777", "aligned_to_human_H1002"])
    for leaf in tree.leaves_below(tree.root):
        name = tree.nodes[leaf].long_id
        sequence = sequences[name]
        alignment = aligner.align(human, sequence)[0]
        positions = dict(alignment.indices.T)
        sites = []
        for index in (776, 1001):
            pos = positions[index]
            sites.append(f"{sequence[pos]}{pos + 1}" if pos >= 0 else "gap")
        writer.writerow([leaf, name.split("|")[0], name.split("UniProtKB=")[1],
                         tree.subfamily_of[leaf], len(sequence), *sites])


if __name__ == "__main__":
    main()
