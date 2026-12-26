# /// script
# requires-python = ">=3.10"
# dependencies = ["biopython==1.85"]
# ///
"""Compare KT2440 HslR to characterized E. coli Hsp15 and check fitness assay coverage."""

import argparse
import csv
from collections import Counter
from pathlib import Path
from shutil import copyfileobj
from tempfile import TemporaryDirectory
from urllib.request import urlopen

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
    parser = argparse.ArgumentParser(
        description=__doc__,
        usage="%(prog)s [DONOR PAO1 RAW_DATA]",
        epilog="With no arguments, download the versioned input files to a temporary directory.",
    )
    parser.add_argument("inputs", type=Path, nargs="*", help=(
        "Offline inputs: P0ACG8 v130 flat file, Q9HTZ4 v116 flat file, and directory with both fitness CSVs"
    ))
    args = parser.parse_args()
    if args.inputs:
        if len(args.inputs) != 3:
            parser.error("supply all three offline inputs, or omit them to download the pinned versions")
        donor, pao1, raw_data = args.inputs
        compare(donor, pao1)
        temperatures(raw_data)
    else:
        fitness_url = (
            "https://raw.githubusercontent.com/fModules/putida-code/"
            "f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data"
        )
        sources = {
            "P0ACG8.txt": "https://rest.uniprot.org/unisave/P0ACG8?versions=130&format=txt",
            "Q9HTZ4.txt": "https://rest.uniprot.org/unisave/Q9HTZ4?versions=116&format=txt",
            "rb_tn_Seq_332.csv": f"{fitness_url}/rb_tn_Seq_332.csv",
            "updated_sample_table.csv": f"{fitness_url}/updated_sample_table.csv",
        }
        with TemporaryDirectory() as tmp:
            directory = Path(tmp)
            for name, url in sources.items():
                with urlopen(url, timeout=60) as response, (directory / name).open("wb") as output:
                    copyfileobj(response, output)
            compare(directory / "P0ACG8.txt", directory / "Q9HTZ4.txt")
            temperatures(directory)
