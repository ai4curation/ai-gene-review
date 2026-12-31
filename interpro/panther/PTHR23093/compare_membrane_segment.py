"""Print the residues aligned to human FAM194C positions 778–798 in PANTHER 19.0."""
from pathlib import Path

from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    sequences = {
        leaf.split("=")[-1]: sequence
        for leaf, sequence in PantherRelease().sequences("PTHR23093").items()
    }
    reference = sequences["Q8ND61"]
    aligner = PairwiseAligner(
        mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10, extend_gap_score=-0.5,
    )
    print(f"Q8ND61 | {reference[777:798]}")
    for accession in ("Q7L0X2", "Q5W0A0", "Q8CDN1"):
        target = sequences[accession]
        reference_indices, target_indices = aligner.align(reference, target)[0].indices
        segment = "".join(
            target[j] if j >= 0 else "-"
            for i, j in zip(reference_indices, target_indices)
            if 777 <= i < 798
        )
        print(f"{accession} | {segment}")

    for gene, accession in (("FAM194C", "Q8ND61"), ("ERICH6", "Q7L0X2"), ("ERICH6B", "Q5W0A0")):
        record = Path("genes/human") / gene / f"{gene}-uniprot.txt"
        spans = [line.split()[2] for line in record.read_text().splitlines() if line.startswith("FT   TRANSMEM ")]
        print(f"{accession} | {len(sequences[accession])} aa | TRANSMEM: {', '.join(spans) or 'unannotated'}")


if __name__ == "__main__":
    main()
