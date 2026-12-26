# /// script
# requires-python = ">=3.10"
# dependencies = ["biopython==1.85"]
# ///
"""Compare KT2440 HslR to characterized E. coli Hsp15 and check fitness assay coverage."""

import argparse
import csv
from collections import Counter
from pathlib import Path

import numpy as np
from Bio import SwissProt
from Bio.Align import Alignment, PairwiseAligner, substitution_matrices


def read_record(path, accession):
    with path.open() as stream:
        record = SwissProt.read(stream)
    if record.accessions[0] != accession:
        raise ValueError(f"Expected {accession} in {path}")
    return record


def compare(donor_path, pao1_path):
    target_path = Path(__file__).resolve().parents[1] / "hslR-uniprot.txt"
    target = read_record(target_path, "Q88R83")
    donor = read_record(donor_path, "P0ACG8")
    aligner = PairwiseAligner(
        mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10, extend_gap_score=-0.5,
    )
    alignment = aligner.align(donor.sequence, target.sequence)[0]
    pairs = [(a, b) for a, b in zip(*alignment) if "-" not in (a, b)]
    print(f"{sum(a == b for a, b in pairs)} identical across {len(pairs)} paired residues")
    print(f"Lengths: donor {len(donor.sequence)}, target {len(target.sequence)}")
    pao1 = read_record(pao1_path, "Q9HTZ4")
    proteins = (donor, target, pao1)
    # Merge pairwise alignments on their common E. coli reference coordinates.
    coord = np.array([[0, len(donor.sequence)]] * len(proteins))
    reference = Alignment([donor.sequence] * len(proteins), coord)
    multiple = reference.mapall([aligner.align(donor.sequence, p.sequence)[0] for p in proteins])
    # Figure 4 of Safdari et al. describes these side chains near the two RNAs.
    for pos in (19, 10, 24, 28, 44, 46):
        col = multiple.inverse_indices[0][pos - 1]
        sites = []
        for protein, idx in zip(proteins, multiple.indices[:, col]):
            mapped = "gap" if idx < 0 else f"{protein.sequence[idx]}{idx + 1}"
            sites.append(f"{protein.accessions[0]} {mapped}")
        print(" / ".join(sites))


def temperatures(directory):
    with (directory / "rb_tn_Seq_332.csv").open() as stream:
        row = next(r for r in csv.DictReader(stream) if r["locusId"] == "PP_0250")
    samples = {k for k, v in row.items() if k != "locusId" and v}
    with (directory / "updated_sample_table.csv").open() as stream:
        metadata = {r["expName"]: r for r in csv.DictReader(stream)}
    counts = Counter(metadata[name]["temperature"] for name in samples)
    print("PP_0250 samples by growth temperature (C):", dict(sorted(counts.items())))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("donor", type=Path, help="P0ACG8 UniSave flat file, version 130")
    parser.add_argument("pao1", type=Path, help="Q9HTZ4 UniSave flat file, version 116")
    parser.add_argument("raw_data", type=Path, help="directory with both published fitness CSVs")
    args = parser.parse_args()
    compare(args.donor, args.pao1)
    temperatures(args.raw_data)
