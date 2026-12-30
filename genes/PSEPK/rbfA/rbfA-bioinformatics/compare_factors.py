# /// script
# requires-python = ">=3.10"
# dependencies = ["biopython==1.85"]
# ///
"""Align the two KT2440 small-subunit assembly factors to their E. coli homologs."""

import argparse
from pathlib import Path

from Bio import Align, SwissProt
from Bio.Align import substitution_matrices


def sequence(path, accession):
    with path.open() as stream:
        record = SwissProt.read(stream)
    if record.accessions[0] != accession:
        raise ValueError(f"Expected {accession} in {path}")
    return record.sequence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("donors", type=Path, help="Directory with P0A7G2.txt and P0A8A8.txt")
    args = parser.parse_args()
    organism = Path(__file__).resolve().parents[2]
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    for gene, native, homolog in (("rbfA", "Q88DV8", "P0A7G2"), ("rimP", "Q88DV5", "P0A8A8")):
        target = sequence(organism / gene / f"{gene}-uniprot.txt", native)
        donor = sequence(args.donors / f"{homolog}.txt", homolog)
        alignment = aligner.align(target, donor)[0]
        pairs = [(i, j) for i, j in alignment.indices.T if i >= 0 and j >= 0]
        identical = sum(target[i] == donor[j] for i, j in pairs)
        print(f"{gene}: {identical}/{len(pairs)} identical ({identical / len(pairs):.1%}), "
              f"{len(pairs)}/{len(target)} target and {len(pairs)}/{len(donor)} donor residues aligned")


if __name__ == "__main__":
    main()
