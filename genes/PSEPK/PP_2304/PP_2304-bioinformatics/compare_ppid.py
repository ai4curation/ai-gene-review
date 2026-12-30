"""Compare the KT2440 protein with the E. coli PpiD used in folding experiments."""
import sys
from pathlib import Path

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices

target = SeqIO.read(Path(__file__).resolve().parents[1] / "PP_2304-uniprot.txt", "swiss")
donor = SeqIO.read(sys.argv[1], "swiss")
if (target.id, donor.id) != ("Q88KI6", "P0ADY1"):
    raise ValueError("Expected the KT2440 target and E. coli K-12 PpiD.")
aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                         open_gap_score=-10, extend_gap_score=-0.5)
alignment = aligner.align(target.seq, donor.seq)[0]
pairs = [(t, e) for t, e in zip(*alignment.indices) if min(t, e) >= 0]
for label, start, end in [("Full length", 1, len(donor)), ("E. coli parvulin construct", 264, 357)]:
    subset = [(t, e) for t, e in pairs if start <= e + 1 <= end]
    matches = sum(target.seq[t] == donor.seq[e] for t, e in subset)
    print(f"{label}: {matches}/{len(subset)} identical paired residues; "
          f"target {subset[0][0]+1}-{subset[-1][0]+1}, donor {start}-{end}")
