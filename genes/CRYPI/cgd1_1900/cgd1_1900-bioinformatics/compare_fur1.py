"""Compare the checked-in Iowa II and budding yeast protein records.

Run with the repository Python environment from any working directory.
Identity is calculated only for columns containing a residue in both proteins.
"""
from pathlib import Path

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices


def main():
    gene_dir = Path(__file__).resolve().parents[1]
    target = SeqIO.read(gene_dir / "cgd1_1900-uniprot.txt", "swiss")
    yeast = SeqIO.read(gene_dir.parents[1] / "yeast/FUR1/FUR1-uniprot.txt", "swiss")

    aligner = PairwiseAligner(
        mode="global",
        substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10,
        extend_gap_score=-0.5,
    )
    alignment = aligner.align(target.seq, yeast.seq)[0]
    pairs = [(i, j) for i, j in zip(*alignment.indices) if i >= 0 and j >= 0]
    identical = sum(target.seq[i] == yeast.seq[j] for i, j in pairs)
    print(f"{target.id} length {len(target)}, {yeast.id} length {len(yeast)}")
    print(f"{identical} identities among {len(pairs)} residue pairs ({identical / len(pairs):.1%})")
    print(f"Paired residues cover {len(pairs)}/{len(yeast)} residues of the yeast protein.")


if __name__ == "__main__":
    main()
