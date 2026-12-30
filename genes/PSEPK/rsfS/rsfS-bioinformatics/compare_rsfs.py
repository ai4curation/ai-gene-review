# /// script
# requires-python = ">=3.10"
# dependencies = ["biopython==1.85"]
# ///
"""Compare the KT2440 RsfS sequence with the assayed K-12 protein and PAO1 graft."""
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import SwissProt
from Bio.Align import PairwiseAligner, substitution_matrices


def main():
    with (Path(__file__).resolve().parents[1] / "rsfS-uniprot.txt").open() as stream:
        target = SwissProt.read(stream)
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    donors = []
    for accession, version in [("P0AAT6", 136), ("Q9HX22", 111)]:
        url = f"https://rest.uniprot.org/unisave/{accession}?versions={version}&format=txt"
        with urlopen(url, timeout=30) as response:
            donor = SwissProt.read(StringIO(response.read().decode()))
        if donor.accessions[0] != accession:
            raise ValueError(f"Expected {accession}")
        donors.append(donor)
        alignment = aligner.align(target.sequence, donor.sequence)[0]
        paired = [(a, b) for a, b in zip(*alignment) if "-" not in (a, b)]
        print(f"{accession} ({len(donor.sequence)} aa): {sum(a == b for a, b in paired)}"
              f" identical / {len(paired)} paired positions; target {len(target.sequence)} aa")

    # Map the RsfS–ObgE contact from supplementary Table S2 on a common K-12 reference.
    ecoli, pao1 = donors
    proteins = (ecoli, target, pao1)
    # Discard insertions relative to the reference so each row has one column per K-12 residue.
    profile = []
    for protein in proteins:
        pair = aligner.align(ecoli.sequence, protein.sequence)[0]
        profile.append(pair.indices[1, pair.inverse_indices[0]])
    for protein, positions in zip(proteins, profile):
        index = positions[46]
        site = "gap" if index < 0 else f"{protein.sequence[index]}{index + 1}"
        print(f"{protein.accessions[0]} {site}")


if __name__ == "__main__":
    main()
