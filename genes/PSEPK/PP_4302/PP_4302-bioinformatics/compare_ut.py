"""Compare PP_4302 with the dvUT pore and extract the two KT2440 urea fitness scores."""
import argparse
import csv
from pathlib import Path

from Bio import SwissProt
from Bio.Align import PairwiseAligner, substitution_matrices


def sequence(path, accession):
    with path.open() as stream:
        entry = SwissProt.read(stream)
    if entry.accessions[0] != accession:
        raise ValueError(f"Expected {accession} in {path}")
    return entry.sequence


def map_filter(donor, target):
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"))
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    mapping = {i: j for i, j in aligner.align(donor, target)[0].indices.T if i >= 0 and j >= 0}
    same = sum(donor[i] == target[j] for i, j in mapping.items())
    print(f"{same}/{len(mapping)} identical aligned residues ({same / len(mapping):.1%}).")
    # Three paired positions in the central selectivity filter (Levin et al., Fig. 3).
    for aa, position in [("V", 25), ("V", 188), ("L", 84), ("L", 247), ("T", 130), ("T", 294)]:
        if donor[position - 1] != aa:
            raise ValueError(f"Expected {aa}{position} in dvUT")
        j = mapping.get(position - 1)
        aligned = "gap" if j is None else f"{target[j]}{j + 1}"
        print(f"{aa}{position} aligns to {aligned}.")


def urea_fitness(raw):
    with (raw / "updated_sample_table.csv").open(newline="") as stream:
        samples = sorted(row["expName"] for row in csv.DictReader(stream)
                         if row["setName"] == "Putida_ML5_set27" and row["expDesc"] == "Urea (N)")
    if len(samples) != 2:
        raise ValueError("Expected two urea nitrogen samples")
    with (raw / "rb_tn_Seq_332.csv").open(newline="") as stream:
        row = next(row for row in csv.DictReader(stream) if row["locusId"] == "PP_4302")
    for sample in samples:
        print(f"{sample}: {row[sample]}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dvut", type=Path, help="UniProtKB Q72CX3 flat file")
    parser.add_argument("pp4302", type=Path, help="UniProtKB Q88EZ8 flat file")
    parser.add_argument("raw", type=Path, help="putida-code/data/raw_data directory")
    args = parser.parse_args()
    map_filter(sequence(args.dvut, "Q72CX3"), sequence(args.pp4302, "Q88EZ8"))
    urea_fitness(args.raw)
