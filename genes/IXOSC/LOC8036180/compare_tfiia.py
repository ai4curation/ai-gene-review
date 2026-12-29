"""Compare the tick RefSeq translation with the pinned PANTHER 19 TFIIA sequences.

From the checkout root: uv run python genes/IXOSC/LOC8036180/compare_tfiia.py
"""
from pathlib import Path

from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    record = Path(__file__).with_name("LOC8036180-uniprot.txt").read_text()
    sequence_lines = record.split("\nSQ   ", 1)[1].split("\n", 1)[1].split("//", 1)[0]
    target = "".join(sequence_lines.split())
    sequences = PantherRelease().sequences("PTHR12694")
    aligner = PairwiseAligner(
        mode="global",
        substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10,
        extend_gap_score=-0.5,
    )
    for accession in ("P52654", "B7Q5G2", "P52655"):
        other = next(seq for key, seq in sequences.items() if key.endswith("|UniProtKB=" + accession))
        alignment = aligner.align(target, other)[0]
        pairs = [(a, b) for a, b in zip(alignment[0], alignment[1]) if "-" not in (a, b)]
        matches = sum(a == b for a, b in pairs)
        print(f"A0ACM8DVX4 ({len(target)} aa) and {accession} ({len(other)} aa) "
              f"share {matches} identical residues in {len(pairs)} residue-paired columns.")
        for label, block in (("first", pairs[:25]), ("last", pairs[-25:])):
            identities = sum(a == b for a, b in block)
            print(f"The {label} 25 paired columns with {accession} contain {identities} identities.")


if __name__ == "__main__":
    main()
