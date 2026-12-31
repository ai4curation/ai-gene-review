"""Compare KT2440 HemW to the assayed E. coli donor and the KT2440 HemN paralog."""
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

genes = Path(__file__).resolve().parents[3]
target = SeqIO.read(genes / "PSEPK/yggW/yggW-uniprot.txt", "swiss")
donor = SeqIO.read(genes / "ECOLI/hemW/hemW-uniprot.txt", "swiss")
paralog = SeqIO.read(genes / "PSEPK/hemN/hemN-uniprot.txt", "swiss")
assert (donor.id, target.id, paralog.id) == ("P52062", "Q88CS9", "Q88F35")

aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                open_gap_score=-10, extend_gap_score=-0.5)
for other in (donor, paralog):
    alignment = aligner.align(other.seq, target.seq)[0]
    pairs = {int(i): int(j) for i, j in alignment.indices.T if i >= 0 and j >= 0}
    identities = sum(other.seq[i] == target.seq[j] for i, j in pairs.items())
    print(f"{other.id} and {target.id} share {identities} identities in {len(pairs)} aligned residue pairs.")
    if other.id == donor.id:
        for site in (16, 20, 23, 25):
            mapped = pairs[site - 1]
            print(f"{donor.id} {donor.seq[site - 1]}{site} aligns to {target.id} {target.seq[mapped]}{mapped + 1}.")
