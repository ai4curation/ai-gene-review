"""Map the mouse eta N-terminal contact site to PANTHER 19.0 reference sequences."""

from Bio import Align
from Bio.Align import substitution_matrices
from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    family = "PTHR37998"
    tree = release.tree(family)
    sequences = release.sequences(family)
    leaves = tree.leaves_below(tree.root)
    mouse = next(node for node in leaves if tree.leaf(node).accession == "D3Z338")
    reference = sequences[tree.nodes[mouse].long_id]
    assert reference[2] == "W"
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -11
    aligner.extend_gap_score = -1
    print("accession", "species", "subfamily", "length", "N-terminus", "aligned_site", sep="\t")
    for node in tree.leaves_below(tree.root):
        leaf = tree.leaf(node)
        sequence = sequences[tree.nodes[node].long_id]
        mouse_index, member_index = aligner.align(reference, sequence)[0].indices
        target = int(member_index[mouse_index == 2][0])
        site = "gap" if target < 0 else f"{sequence[target]}{target + 1}"
        print(leaf.accession, leaf.organism, tree.subfamily_of[node], len(sequence), sequence[:12], site, sep="\t")


if __name__ == "__main__":
    main()
