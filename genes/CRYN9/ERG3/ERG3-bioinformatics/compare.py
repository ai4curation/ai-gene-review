"""Compare H99 CNAG_00519 with three fungal branches in PANTHER 19.0."""

import argparse
from pathlib import Path

from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.gene_phylo import uniprot_sequence
from ai_gene_review.etl.panther_release import PantherRelease


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path, help="Local PANTHER 19.0 SQLite release")
    args = parser.parse_args()
    release = PantherRelease(args.database)
    family = "PTHR11863"
    tree = release.tree(family)
    query_file = Path(__file__).resolve().parents[1] / "ERG3-uniprot.txt"
    query = uniprot_sequence(query_file.read_text())
    sequences = {
        long_id.rsplit("=", 1)[-1]: sequence.replace("-", "").replace(".", "").upper()
        for long_id, sequence in release.sequences(family).items()
    }
    aligner = PairwiseAligner(
        mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10, extend_gap_score=-0.5,
    )
    print("accession\tlength\tidentical\tpaired\tscore")
    for accession in ("Q5KNX1", "Q5KKN5", "Q5KM26", "P32353", "P53045", "P38992"):
        reference = sequences[accession]
        alignment = aligner.align(query, reference)[0]
        pairs = [(i, j) for i, j in zip(*alignment.indices) if i >= 0 and j >= 0]
        identical = sum(query[i] == reference[j] for i, j in pairs)
        print(accession, len(reference), identical, len(pairs), alignment.score, sep="\t")
    for accession in ("Q5KNX1", "P32353"):
        leaf = tree.find_leaf(f"UniProtKB:{accession}")
        ancestors = [tree.ptn_of.get(an) for an in tree.lineage(leaf)]
        for node in ("PTN000221192", "PTN008528770"):
            print(accession, tree.ptn_of[leaf], node, node in ancestors, sep="\t")


if __name__ == "__main__":
    main()
