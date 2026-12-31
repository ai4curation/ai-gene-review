"""Compare the PTHR23118 family site and the RH and ME49 ACL sequences."""
from pathlib import Path

import yaml
from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main():
    folder = Path(__file__).resolve().parent
    root = folder.parents[3]
    family = root / "interpro/panther/PTHR23118/PTHR23118-review.yaml"
    sites = yaml.safe_load(family.read_text())["residue_sites"]
    site = next(item for item in sites if item["site_id"] == "catalytic_residues")
    anchor = SeqIO.read(root / "genes/human/ACLY/ACLY-uniprot.txt", "swiss")
    target = SeqIO.read(folder.parent / "TGME49_223840-uniprot.txt", "swiss")
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -11
    aligner.extend_gap_score = -1
    alignment = aligner.align(anchor.seq, target.seq)[0]
    positions = dict(zip(*alignment.indices))

    print("P53396.3\tS8GEP4.1")
    for row in site["residues"]:
        a = row["position"] - 1
        assert anchor.seq[a] in row["expected"]
        b = positions[a]
        mapped = f"{target.seq[b]}{b + 1}" if b >= 0 else "gap"
        print(f"{anchor.seq[a]}{a + 1}\t{mapped}")


    donor = SeqIO.read(folder / "A7LNF0-uniprot-v70.txt", "swiss")
    rh_alignment = aligner.align(donor.seq, target.seq)[0]
    counts = rh_alignment.counts()
    print(
        f"RH {donor.id} and ME49 {target.id} have {counts.identities} identical "
        f"residues in a global alignment of {rh_alignment.length} columns "
        f"with {counts.gaps} gaps."
    )


if __name__ == "__main__":
    main()
