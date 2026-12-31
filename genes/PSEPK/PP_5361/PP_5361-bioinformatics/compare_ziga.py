"""Map the measured A1S_3411 zinc and nucleotide sites to KT2440 PP_5361.

Pass the ENA CDS FASTA for ABO13800.2 (using the ENA browser FASTA endpoint)
and the PA5535 UniSave entry 111 text as the two positional arguments.
"""
import re
import sys
from pathlib import Path

from Bio import SeqIO, SwissProt
from Bio.Align import PairwiseAligner, substitution_matrices


def read_uniprot(path):
    with Path(path).open() as handle:
        return SwissProt.read(handle)


target = read_uniprot(Path(__file__).resolve().parents[1] / "PP_5361-uniprot.txt")
donor_cds = SeqIO.read(sys.argv[1], "fasta")
assert "ABO13800.2" in donor_cds.id
ab = str(donor_cds.seq.translate(table=11, cds=True))
pa = read_uniprot(sys.argv[2])
assert pa.accessions[0] == "Q9HT39"
aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"))
aligner.open_gap_score = -10
aligner.extend_gap_score = -0.5
for accession, donor in [("ABO13800.2", ab), ("Q9HT39", pa.sequence)]:
    alignment = aligner.align(donor, target.sequence)[0]
    paired = {int(a): int(b) for a, b in alignment.indices.T if a >= 0 and b >= 0}
    ident = sum(donor[a] == target.sequence[b] for a, b in paired.items())
    print(f"{accession} ({len(donor)} aa) and Q88C22 ({len(target.sequence)} aa): "
          f"{ident}/{len(paired)} paired residues identical.")
    for pattern in (r"G....GK[ST]", r"C.CC"):
        hits = list(re.finditer(pattern, donor[:130]))
        assert len(hits) == 1
        start, stop = hits[0].span()
        positions = [paired[a] for a in range(start, stop)]
        assert positions == list(range(positions[0], positions[-1] + 1))
        left, right = positions[0], positions[-1] + 1
        print(f"{accession} {start+1}-{stop} {donor[start:stop]} aligns to "
              f"Q88C22 {left+1}-{right} {target.sequence[left:right]}.")
