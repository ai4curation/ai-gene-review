"""Compare the canonical human BEN segment with PANTHER 19.0 reference leaves."""
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    record = SeqIO.read(Path(__file__).resolve().parents[1] / "BEND4-uniprot.txt", "swiss")
    domain, = [f for f in record.features if f.type == "DOMAIN" and f.qualifiers.get("note") == "BEN"]
    human_ben = str(domain.extract(record.seq))
    aligner = Align.PairwiseAligner(mode="local")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -11
    aligner.extend_gap_score = -1
    release = PantherRelease()
    tree = release.tree("PTHR35082")
    sequences = release.sequences("PTHR35082")
    print("PANTHER", release.manifest()["release"], "PTHR35082", tree.nodes[tree.root].taxon)
    print("accession\tspecies\tsubfamily\thuman BEN residues paired (of 109)\tidentical pairs\tidentity of paired positions (%)")
    for node in sorted(tree.leaves_below(tree.root), key=lambda n: tree.leaf(n).organism):
        leaf = tree.leaf(node)
        leaf_sequence = sequences[tree.nodes[node].long_id]
        aligned = aligner.align(human_ben, leaf_sequence)[0]
        paired = [(i, j) for i, j in aligned.indices.T if i >= 0 and j >= 0]
        identical = sum(human_ben[i] == leaf_sequence[j] for i, j in paired)
        if leaf.accession == "Q6ZU67":
            assert len(paired) == identical == len(human_ben) == 109
        percent_identity = 100 * identical / len(paired)
        print(leaf.accession, leaf.organism, tree.subfamily_of[node], len(paired), identical, f"{percent_identity:.1f}", sep="\t")


if __name__ == "__main__":
    main()
