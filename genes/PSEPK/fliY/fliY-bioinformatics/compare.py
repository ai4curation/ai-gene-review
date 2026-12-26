# /// script
# requires-python = ">=3.10"
# dependencies = ["biopython==1.85"]
# ///
"""Compare the KT2440 proteins with the biochemically studied E. coli system.

Run with Biopython. The optional directory contains UniProt text records named
ACCESSION.txt. Without a directory, records are retrieved from UniProtKB.
"""
import argparse
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SwissProt
from Bio.Align import substitution_matrices


def record(accession, directory):
    if directory:
        text = (directory / f"{accession}.txt").read_text()
    else:
        with urlopen(f"https://rest.uniprot.org/uniprotkb/{accession}.txt", timeout=30) as stream:
            text = stream.read().decode()
    return SwissProt.read(StringIO(text))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--records", type=Path)
    args = parser.parse_args()
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    for target, comparator in [("Q88RA6", "P0AEM9"), ("Q88CM3", "P0AEM9"), ("Q88RA7", "P0AFT2")]:
        left = record(target, args.records)
        right = record(comparator, args.records)
        alignment = aligner.align(left.sequence, right.sequence)[0]
        print(f"{target}.{left.sequence_update[1]} / {comparator}.{right.sequence_update[1]}: "
              f"{alignment.counts().identities} identities in {alignment.shape[1]} columns "
              f"(lengths {len(left.sequence)}, {len(right.sequence)})")


if __name__ == "__main__":
    main()
