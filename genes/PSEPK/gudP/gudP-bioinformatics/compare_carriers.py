"""Compare the two KT2440 permeases with experimentally tested E. coli carriers."""
from pathlib import Path

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices

here = Path(__file__).resolve().parent
psepk = here.parents[1]
aligner = PairwiseAligner(
    mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
    open_gap_score=-10, extend_gap_score=-0.5,
)

for gene in ("gudP", "PP_4758"):
    target = SeqIO.read(psepk / gene / f"{gene}-uniprot.txt", "swiss")
    for path in sorted(here.glob("*-uniprot.txt")):
        donor = SeqIO.read(path, "swiss")
        aln = aligner.align(target.seq, donor.seq)[0]
        matches = aln.counts().identities
        print(f"{target.id} {donor.id} {matches}/{aln.length} {100 * matches / aln.length:.1f}%")
