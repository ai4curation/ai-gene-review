"""Compare the KT2440 stalk protein to the biochemically characterized E. coli bL12."""

from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

target_path = Path(__file__).resolve().parents[1] / "rplL-uniprot.txt"
target = SeqIO.read(target_path, "swiss")
with urlopen("https://rest.uniprot.org/unisave/P0A7K2?format=txt&versions=165", timeout=30) as response:
    donor = SeqIO.read(StringIO(response.read().decode()), "swiss")

aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                open_gap_score=-10, extend_gap_score=-0.5)
alignment = aligner.align(target.seq, donor.seq)[0]
counts = alignment.counts()
print(f"KT2440 bL12 (P0A157, {len(target)} residues) and E. coli K-12 bL12 (P0A7K2, "
      f"{len(donor)} residues) share {counts.identities} identities over "
      f"{counts.identities + counts.mismatches} aligned residue pairs.")
print(alignment)

# Use the E. coli sequence as the common coordinate axis for the two Pseudomonas proteins.
with urlopen("https://rest.uniprot.org/unisave/Q9HWC8?format=txt&versions=133", timeout=30) as response:
    pao1 = SeqIO.read(StringIO(response.read().decode()), "swiss")
pao_alignment = aligner.align(pao1.seq, donor.seq)[0]
print("Mature EC site\tP0A7K2\tP0A157\tQ9HWC8")
for mature_site in (66, 67, 68, 70, 79, 80, 82):
    # The paper numbers the mature chain. Its first residue is position 2 in UniProt.
    labels = []
    for pair in (alignment, pao_alignment):
        target_indices, donor_indices = pair.indices
        column, = (donor_indices == mature_site).nonzero()[0]
        index = target_indices[column]
        assert index >= 0
        labels.append(f"{pair.target[index]}{index + 1}")
    print(f"{donor.seq[mature_site]}{mature_site}\t{donor.seq[mature_site]}{mature_site + 1}\t" + "\t".join(labels))
