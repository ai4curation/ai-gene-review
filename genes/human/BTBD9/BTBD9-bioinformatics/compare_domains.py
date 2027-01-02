"""Compare human BTB/BACK regions with PANTHER 19.0 BTBD9 reference sequences."""
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    record = SeqIO.read(Path(__file__).resolve().parents[1] / "BTBD9-uniprot.txt", "swiss")
    domains = [feature for feature in record.features if feature.type == "DOMAIN"]
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -11
    aligner.extend_gap_score = -1
    release = PantherRelease()
    tree = release.tree("PTHR46306")
    sequences = release.sequences("PTHR46306")
    labels = [f.qualifiers["note"] + " paired/identical" for f in domains]
    print("accession", "species", "subfamily", "length", *labels, sep="\t")
    for node in tree.leaves_below(tree.root):
        leaf = tree.leaf(node)
        seq = sequences[tree.nodes[node].long_id]
        alignment = aligner.align(str(record.seq), seq)[0]
        query, subject = alignment.indices
        counts = []
        for feature in domains:
            region = (query >= int(feature.location.start)) & (query < int(feature.location.end))
            pairs = [(i, j) for i, j in zip(query[region], subject[region]) if j >= 0]
            matches = sum(record.seq[i] == seq[j] for i, j in pairs)
            counts.append(f"{len(pairs)}/{matches}")
        print(leaf.accession, leaf.organism, tree.subfamily_of[node], len(seq), *counts, sep="\t")


if __name__ == "__main__":
    main()
