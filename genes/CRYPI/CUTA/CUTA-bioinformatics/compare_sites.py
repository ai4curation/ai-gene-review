"""Map the proposed bacterial Cu ligands and comparison residue Cys79 onto two homologs."""
from pathlib import Path

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices

HERE = Path(__file__).resolve().parent
bacterial = SeqIO.read(HERE / "P69488.fasta", "fasta").seq
plant = SeqIO.read(HERE / "P93009.fasta", "fasta").seq
parasite = SeqIO.read(HERE.parent / "CUTA-uniprot.txt", "swiss").seq
aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                          open_gap_score=-10, extend_gap_score=-0.5)
for name, sequence in (("Q5CX58", parasite), ("P93009", plant)):
    alignments = aligner.align(bacterial, sequence)
    for position in (16, 79, 83, 84):
        calls = set()
        for alignment in alignments:
            indices = alignment.indices
            column = next(i for i, value in enumerate(indices[0]) if value == position - 1)
            index = indices[1, column]
            calls.add("gap" if index < 0 else f"{sequence[index]}{index + 1}")
        print(f"P69488 {bacterial[position - 1]}{position} -> {name} {', '.join(sorted(calls))}")
