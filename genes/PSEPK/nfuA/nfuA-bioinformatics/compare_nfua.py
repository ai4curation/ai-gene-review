"""Map the two E. coli NfuA ligands onto the KT2440 ortholog."""
import argparse
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--donor", type=Path, help="Local copy of P63020, UniSave version 155")
args = parser.parse_args()
url = "https://rest.uniprot.org/unisave/P63020?format=txt&versions=155"
if args.donor:
    donor_text = args.donor.read_text()
else:
    with urlopen(url, timeout=45) as response:
        donor_text = response.read().decode()
assert "entry version 155." in donor_text
donor = SeqIO.read(StringIO(donor_text), "swiss")
target = SeqIO.read(Path(__file__).resolve().parents[1] / "nfuA-uniprot.txt", "swiss")
assert (donor.id, target.id) == ("P63020", "Q88KB2")
aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                 open_gap_score=-10, extend_gap_score=-0.5)
alignment = aligner.align(donor.seq, target.seq)[0]
pairs = {int(i): int(j) for i, j in alignment.indices.T if i >= 0 and j >= 0}
identical = sum(donor.seq[i] == target.seq[j] for i, j in pairs.items())
print(f"The full-length alignment has {identical} identities in {len(pairs)} aligned residue pairs "
      f"({len(donor)} residues in P63020 and {len(target)} in Q88KB2).")
for site in (149, 152):
    pos = pairs[site - 1]
    assert donor.seq[site - 1] == target.seq[pos] == "C"
    print(f"E. coli NfuA Cys{site} aligns to KT2440 NfuA Cys{pos + 1}.")
