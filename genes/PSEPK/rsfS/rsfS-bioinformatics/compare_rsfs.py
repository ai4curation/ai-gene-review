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
    for accession, version in [("P0AAT6", 136), ("Q9HX22", 111)]:
        url = f"https://rest.uniprot.org/unisave/{accession}?versions={version}&format=txt"
        with urlopen(url, timeout=30) as response:
            donor = SwissProt.read(StringIO(response.read().decode()))
        if donor.accessions[0] != accession:
            raise ValueError(f"Expected {accession}")
        alignment = aligner.align(target.sequence, donor.sequence)[0]
        paired = [(a, b) for a, b in zip(*alignment) if "-" not in (a, b)]
        print(f"{accession} ({len(donor.sequence)} aa): {sum(a == b for a, b in paired)}"
              f" identical / {len(paired)} paired positions; target {len(target.sequence)} aa")


if __name__ == "__main__":
    main()
