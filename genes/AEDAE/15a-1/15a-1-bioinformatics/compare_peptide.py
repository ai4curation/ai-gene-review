"""Compare the donor feature and published peptide with the full 15a-1 precursor."""

import re
from pathlib import Path

from Bio import SeqIO
from Bio.SeqUtils import seq1


def main() -> None:
    root = Path(__file__).resolve().parents[4]
    genes = root / "genes/AEDAE"
    target = SeqIO.read(genes / "15a-1/15a-1-uniprot.txt", "swiss")
    donor = SeqIO.read(genes / "15a-2/15a-2-uniprot.txt", "swiss")
    if (target.id, donor.id) != ("Q16KE2", "P19425"):
        raise ValueError("Unexpected precursor accession")
    feature, = (f for f in donor.features if f.type == "PEPTIDE" and f.id == "PRO_0000044226")
    abstract = (root / "publications/PMID_2394318.md").read_text()
    residues, = re.findall(r"NH2-((?:[A-Z][a-z]{2}-)+)COOH", abstract)
    published = seq1(residues.replace("-", ""))
    precursor = str(target.seq)
    print(f"{target.id} precursor: {len(precursor)} residues")
    for source, peptide in [(feature.id, str(feature.extract(donor.seq))), ("PMID:2394318", published)]:
        print(f"{source}: {peptide}, {precursor.count(peptide)} exact matches")
    for motif in ["DYP", "APPPPPP"]:
        matches = re.finditer(f"(?={motif})", precursor)
        intervals = [f"{m.start()+1}-{m.start()+len(motif)}" for m in matches]
        print(f"{motif}: {', '.join(intervals) or 'absent'} (one-based, inclusive)")


if __name__ == "__main__":
    main()
