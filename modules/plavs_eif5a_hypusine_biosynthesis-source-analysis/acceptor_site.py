"""Map the experimentally annotated human eIF5A acceptor to the Sal-1 sequence."""
from pathlib import Path

from Bio import SeqIO


genes = Path(__file__).resolve().parents[2] / "genes"
human = SeqIO.read(genes / "human/EIF5A/EIF5A-uniprot.txt", "swiss")
sal1 = SeqIO.read(genes / "PLAVS/PVX_084255/PVX_084255-uniprot.txt", "swiss")
site, = [
    feature.location for feature in human.features
    if feature.type == "MOD_RES" and feature.qualifiers.get("note") == "Hypusine"
]
assert len(site) == 1
flank = 5
window = human.seq[site.start - flank : site.end + flank]
assert len(window) == 2 * flank + 1 and window[flank] == "K"

for protein in (human, sal1):
    assert protein.seq.count(window) == 1, f"Expected one acceptor window in {protein.id}"
    start = protein.seq.index(window) + 1
    print(f"{protein.id}  {len(protein)} aa  {start}-{start + len(window) - 1}  "
          f"{window}  Lys{start + flank}")
