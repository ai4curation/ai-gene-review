"""Score every 19-residue window in frozen UniProt terminal segments (TSV)."""

import argparse
import csv
import sys
from pathlib import Path

# Kyte–Doolittle hydropathy, in tenths to compare windows without rounding.
HYDROPATHY = {
    "A": 18, "C": 25, "D": -35, "E": -35, "F": 28, "G": -4, "H": -32,
    "I": 45, "K": -39, "L": 38, "M": 19, "N": -35, "P": -16, "Q": -35,
    "R": -45, "S": -8, "T": -7, "V": 42, "W": -9, "Y": -13,
}
WINDOW = 19
TAIL_LENGTH = 52
CUTOFF_TENTHS = 16


def score_segment(row):
    sequence = "" if row["terminal_52"] == "NA" else row["terminal_52"]
    length = int(row["length"] or 0)
    if len(sequence) != min(length, TAIL_LENGTH) or length < 0:
        raise ValueError(f"{row['accession']}: terminal segment and length disagree")
    if not sequence:
        return "", "", "", "no_sequence"
    if len(sequence) < WINDOW:
        return "", "", "", "too_short"
    if set(sequence).difference(HYDROPATHY):
        raise ValueError(f"{row['accession']}: unrecognized amino acid")

    scores = [
        sum(HYDROPATHY[residue] for residue in sequence[start:start + WINDOW])
        for start in range(len(sequence) - WINDOW + 1)
    ]
    best = max(scores)
    first = length - len(sequence) + scores.index(best) + 1
    status = "meets_cutoff" if best >= WINDOW * CUTOFF_TENTHS else "below_cutoff"
    return first, first + WINDOW - 1, f"{best / (10 * WINDOW):.4f}", status


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("segments", type=Path)
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["leaf", "accession", "start", "end", "mean_hydropathy", "status"])
    with args.segments.open(newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            writer.writerow([row["leaf"], row["accession"], *score_segment(row)])


if __name__ == "__main__":
    main()
