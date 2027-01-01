"""Compare the mature human BPIFA3 chain with PANTHER 19.0 reference leaves."""
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    record = SeqIO.read(Path(__file__).resolve().parents[1] / "BPIFA3-uniprot.txt", "swiss")
    chain, = [f for f in record.features if f.type == "CHAIN"]
    query = str(chain.extract(record.seq))
    aligner = Align.PairwiseAligner(mode="local")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -11
    aligner.extend_gap_score = -1
    release = PantherRelease()
    tree = release.tree("PTHR47736")
    sequences = release.sequences("PTHR47736")
    print("PANTHER", release.manifest()["release"], "PTHR47736", tree.nodes[tree.root].taxon or "duplication root")
    print("accession\tspecies\tsubfamily\thuman mature-chain positions paired (of 233)\tidentical pairs")
    for node in sorted(tree.leaves_below(tree.root), key=lambda n: tree.leaf(n).organism):
        leaf = tree.leaf(node)
        aligned = aligner.align(query, sequences[tree.nodes[node].long_id])[0]
        paired = [(i, j) for i, j in aligned.indices.T if i >= 0 and j >= 0]
        identical = sum(query[i] == aligned.query[j] for i, j in paired)
        print(leaf.accession, leaf.organism, tree.subfamily_of[node], len(paired), identical, sep="\t")


if __name__ == "__main__":
    main()
