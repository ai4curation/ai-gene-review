# /// script
# requires-python = ">=3.10"
# dependencies = ["biopython==1.85"]
# ///
"""Compare KT2440 EF-Ts with the two experimentally characterized homologs."""

import argparse
import csv
from pathlib import Path

from Bio import SwissProt
from Bio.Align import PairwiseAligner, substitution_matrices


def read_sequence(path, accession):
    with path.open() as stream:
        record = SwissProt.read(stream)
    if record.accessions[0] != accession:
        raise ValueError(f"Expected {accession} in {path}, found {record.accessions[0]}")
    return record.sequence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pao1", type=Path, help="UniSave flat file for O82851")
    parser.add_argument("k12", type=Path, help="UniSave flat file for P0A6P1")
    parser.add_argument("--fitness", type=Path, help="optional KT2440 rb_tn_Seq_332.csv")
    args = parser.parse_args()

    target = Path(__file__).resolve().parents[1] / "tsf-uniprot.txt"
    sequence = read_sequence(target, "Q88MH9")
    aligner = PairwiseAligner(
        mode="global",
        substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10,
        extend_gap_score=-0.5,
    )
    print("target\tdonor\ttarget_length\tdonor_length\tpaired\tidentical")
    for accession, path in [("O82851", args.pao1), ("P0A6P1", args.k12)]:
        donor = read_sequence(path, accession)
        alignment = aligner.align(sequence, donor)[0]
        pairs = [(a, b) for a, b in zip(*alignment) if "-" not in (a, b)]
        identical = sum(a == b for a, b in pairs)
        print("Q88MH9", accession, len(sequence), len(donor), len(pairs), identical, sep="\t")

    if args.fitness:
        with args.fitness.open(newline="") as stream:
            reader = csv.DictReader(stream)
            if not reader.fieldnames or reader.fieldnames[0] != "locusId":
                raise ValueError("Expected locusId as the first fitness matrix column")
            loci = [row["locusId"] for row in reader]
            experiments = len(reader.fieldnames) - 1
        print(f"Fitness matrix: {len(loci)} locus rows, {experiments} experiments, "
              f"{loci.count('PP_1592')} PP_1592 rows")


if __name__ == "__main__":
    main()
