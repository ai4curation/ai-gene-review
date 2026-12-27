"""Compare both human TM segments and their cytoplasmic flanks in PANTHER 19.0."""

from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    record = SeqIO.read(Path(__file__).resolve().parents[1] / "CATSPERQ-uniprot.txt", "swiss")
    release = PantherRelease()
    family = "PTHR35442"
    tree = release.tree(family)
    sequences = release.sequences(family)
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -11
    aligner.extend_gap_score = -1
    regions = [f for f in record.features if f.type in ("TRANSMEM", "TOPO_DOM")]
    leaf_ids = {tree.leaf(n).accession: n for n in tree.leaves_below(tree.root)}
    ancestor = tree.nodes[tree.mrca(leaf_ids["Q2WGJ8"], leaf_ids["A0A2R8VHF7"])]
    print(f"Human–mouse common ancestor: {ancestor.event}, {ancestor.taxon}")
    labels = [f"{f.type}:{int(f.location.start)+1}-{f.location.end}" for f in regions]
    print("accession", "species", "subfamily", "length", *labels, sep="\t")
    for node in tree.leaves_below(tree.root):
        leaf = tree.leaf(node)
        sequence = sequences[tree.nodes[node].long_id]
        human, target = aligner.align(str(record.seq), sequence)[0].indices
        counts = []
        for region in regions:
            paired = (human >= int(region.location.start)) & (human < int(region.location.end)) & (target >= 0)
            matches = sum(record.seq[i] == sequence[j] for i, j in zip(human[paired], target[paired]))
            counts.append(f"{paired.sum()}/{matches}")
        print(leaf.accession, leaf.organism, tree.subfamily_of[node], len(sequence), *counts, sep="\t")


if __name__ == "__main__":
    main()
