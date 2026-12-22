"""Calculate global identities to the two E. coli carriers assayed by Núñez et al."""
from pathlib import Path

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices

folder = Path(__file__).resolve().parent
target = SeqIO.read(folder.parent / "lldP-uniprot.txt", "swiss")
aligner = PairwiseAligner(
    mode="global",
    substitution_matrix=substitution_matrices.load("BLOSUM62"),
    open_gap_score=-10,
    extend_gap_score=-0.5,
)
for path in sorted(folder.glob("*-uniprot.txt")):
    homolog = SeqIO.read(path, "swiss")
    alignment = aligner.align(target.seq, homolog.seq)[0]
    matches = alignment.counts().identities
    print(f"{homolog.id}: {matches}/{alignment.length} ({100 * matches / alignment.length:.1f}%)")
