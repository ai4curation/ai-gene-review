"""Reproduce the mapping of the fly M-region arginines using the two archived sequences."""
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

here = Path(__file__).resolve().parent
fly = SeqIO.read(here / "Q9VTL1.fasta", "fasta")
mosquito = SeqIO.read(here.parents[1] / "AAEL000241-uniprot.txt", "swiss")
aligner = Align.PairwiseAligner(
    mode="global",
    substitution_matrix=substitution_matrices.load("BLOSUM62"),
    open_gap_score=-10,
    extend_gap_score=-0.5,
)
alignments = aligner.align(fly.seq, mosquito.seq)
if len(alignments) != 1:
    raise ValueError("Expected one optimal alignment for the archived sequences.")
fly_indices, mosquito_indices = alignments[0].indices
for position in (191, 216):
    column = list(fly_indices).index(position - 1)
    target_index = mosquito_indices[column]
    if target_index < 0:
        raise ValueError(f"Fly site {position} aligns to a gap.")
    print(f"Q9VTL1 {fly.seq[position - 1]}{position} -> Q17PT6 {mosquito.seq[target_index]}{target_index + 1}")
