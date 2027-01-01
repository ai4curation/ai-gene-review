"""Compare the archived ME49, RH-88 and S. cerevisiae TAL protein records."""
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

folder = Path(__file__).resolve().parent
me49 = SeqIO.read(folder.parent / "TGME49_229360-uniprot.txt", "swiss")
rh = SeqIO.read(folder / "A0A7J6K441-uniprot-v18.txt", "swiss")
yeast = SeqIO.read(folder.parents[2] / "yeast/TAL1/TAL1-uniprot.txt", "swiss")

aligner = Align.PairwiseAligner(mode="global")
aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
aligner.open_gap_score = -11
aligner.extend_gap_score = -1

pair = aligner.align(me49.seq, rh.seq)[0]
counts = pair.counts()
print(f"ME49 {me49.id} ({len(me49)} aa) and RH-88 {rh.id} ({len(rh)} aa) "
      f"have {counts.identities} identical residues in {pair.shape[1]} alignment "
      f"columns, with {counts.mismatches} substitutions and {counts.gaps} gap columns.")

site = 144
alignment = aligner.align(yeast.seq, me49.seq)[0]
column = list(alignment.indices[0]).index(site - 1)
position = alignment.indices[1, column]
assert position >= 0 and yeast.seq[site - 1] == "K"
print(f"Yeast {yeast.id} K{site} aligns to ME49 {me49.id} "
      f"{me49.seq[position]}{position + 1}.")
