"""Compare the two UniProtKB records cited in the Af293 Erg2 ISS review."""

from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main() -> None:
    gene_dir = Path(__file__).resolve().parents[1]
    target = SeqIO.read(gene_dir / "erg2-uniprot.txt", "swiss")
    donor = SeqIO.read(gene_dir.parents[1] / "yeast/ERG2/ERG2-uniprot.txt", "swiss")
    aligner = Align.PairwiseAligner(
        mode="global",
        substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10,
        extend_gap_score=-0.5,
    )
    alignment = aligner.align(target.seq, donor.seq)[0]
    counts = alignment.counts()
    paired = counts.identities + counts.mismatches
    print(f"{target.id} and {donor.id} share {counts.identities} identical residues across {paired} paired positions.")
    print(f"Identity among paired positions: {counts.identities / paired:.1%}")
    for record in (target, donor):
        print(f"{record.id} coverage: {paired}/{len(record)} ({paired / len(record):.1%})")


if __name__ == "__main__":
    main()
