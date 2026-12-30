"""Compare KT2440 uL1 with the archived E. coli K-12 sequence (Biopython)."""
from pathlib import Path
from urllib.request import urlopen

from Bio.Align import PairwiseAligner, substitution_matrices


def sequence(record):
    lines = record.split("\nSQ   SEQUENCE", 1)[1].split("\n", 1)[1]
    return "".join(lines.split("//", 1)[0].split())


target = sequence((Path(__file__).resolve().parents[1] / "rplA-uniprot.txt").read_text())
url = "https://rest.uniprot.org/unisave/P0A7L0?format=txt&versions=169"
with urlopen(url, timeout=30) as response:
    donor = sequence(response.read().decode())
aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                          open_gap_score=-10, extend_gap_score=-0.5)
alignment = aligner.align(target, donor)[0]
counts = alignment.counts()
print(f"KT2440 uL1 (Q88QP4, {len(target)} residues) and E. coli K-12 uL1 "
      f"(P0A7L0, {len(donor)} residues) share {counts.identities} identities across "
      f"{counts.identities + counts.mismatches} aligned residue pairs.")
