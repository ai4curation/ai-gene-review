"""Map the four E. coli Hsp33 ligands onto the KT2440 ortholog."""
import argparse
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--donor", type=Path, help="Local copy of P0A6Y5, UniSave version 151")
args = parser.parse_args()
url = "https://rest.uniprot.org/unisave/P0A6Y5?format=txt&versions=151"
if args.donor:
    donor_text = args.donor.read_text()
else:
    with urlopen(url, timeout=45) as response:
        donor_text = response.read().decode()
assert "entry version 151." in donor_text
donor = SeqIO.read(StringIO(donor_text), "swiss")
target = SeqIO.read(Path(__file__).resolve().parents[1] / "hslO-uniprot.txt", "swiss")
assert (donor.id, target.id) == ("P0A6Y5", "Q88R81")
aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                 open_gap_score=-10, extend_gap_score=-0.5)
alignment = aligner.align(donor.seq, target.seq)[0]
pairs = {int(i): int(j) for i, j in alignment.indices.T if i >= 0 and j >= 0}
identical = sum(donor.seq[i] == target.seq[j] for i, j in pairs.items())
print(f"The full-length alignment has {identical} identities in {len(pairs)} aligned residue pairs "
      f"({len(donor)} residues in P0A6Y5 and {len(target)} in Q88R81).")
for site in (230, 232, 263, 266):
    pos = pairs[site - 1]
    assert donor.seq[site - 1] == target.seq[pos] == "C"
    print(f"E. coli Hsp33 Cys{site} aligns to KT2440 Hsp33 Cys{pos + 1}.")
