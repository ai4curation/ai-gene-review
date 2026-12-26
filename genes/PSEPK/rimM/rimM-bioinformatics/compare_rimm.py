"""Map the two E. coli RimM tyrosines to KT2440 by a full-length alignment."""

import argparse
from pathlib import Path

from Bio import Align, SwissProt
from Bio.Align import substitution_matrices


def read_sequence(path, accession):
    with path.open() as stream:
        record = SwissProt.read(stream)
    if record.accessions[0] != accession:
        raise ValueError(f"Expected {accession} in {path}")
    return record.sequence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("donor", type=Path, help="P0A7X6 Swiss-Prot flat file")
    args = parser.parse_args()
    donor = read_sequence(args.donor, "P0A7X6")
    target = read_sequence(Path(__file__).resolve().parents[1] / "rimM-uniprot.txt", "Q88MV5")
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(donor, target)[0]
    pairs = [(i, j) for i, j in alignment.indices.T if i >= 0 and j >= 0]
    identical = sum(donor[i] == target[j] for i, j in pairs)
    print(f"{identical}/{len(pairs)} identical residue pairs ({identical / len(pairs):.1%})")
    print(f"Coverage {len(pairs)}/{len(donor)} donor and {len(pairs)}/{len(target)} target residues")
    for position in (106, 107):
        i = position - 1
        j = dict(pairs).get(i)
        mapped = "gap" if j is None else f"{target[j]}{j + 1}"
        print(f"{donor[i]}{position} -> {mapped}")


if __name__ == "__main__":
    main()
