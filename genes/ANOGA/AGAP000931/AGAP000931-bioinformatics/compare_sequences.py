"""Compare the Anopheles and human UPF0729 sequences in the curated flat files."""

from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main():
    gene_dir = Path(__file__).resolve().parents[1]
    mosquito = SeqIO.read(gene_dir / "AGAP000931-uniprot.txt", "swiss").seq
    human = SeqIO.read(
        gene_dir.parents[1] / "human/C18orf32/C18orf32-uniprot.txt", "swiss"
    ).seq
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(human, mosquito)[0]

    first_twenty = sum(a == b for a, b in zip(human[:20], mosquito[:20]))
    print("# Comparison of mosquito Q7PSY2 and human Q8TCD1")
    print()
    print(f"The first 20 residues contain {first_twenty} ungapped positional identities.")
    print()
    for start, end in [(1, 37), (38, len(human))]:
        pairs = [(i, j) for i, j in alignment.indices.T if start <= i + 1 <= end and j >= 0]
        identical = sum(human[i] == mosquito[j] for i, j in pairs)
        print(f"Human residues {start}–{end} align to {len(pairs)} mosquito residues "
              f"with {identical} identities.")
    print()
    print("The alignment uses the first optimal global Biopython alignment with BLOSUM62, "
          "a gap-opening score of −10 and a gap-extension score of −0.5. "
          "Columns with a gap in either sequence are excluded from the regional counts.")
    print()
    print("Regenerate this report with `python compare_sequences.py > RESULTS.md` "
          "from this directory.")


if __name__ == "__main__":
    main()
