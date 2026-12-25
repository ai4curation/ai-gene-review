# /// script
# dependencies = ["biopython==1.85"]
# ///
"""Compare the KT2440, K-12 and PAO1 Kbp proteins and inspect KT2440 fitness."""

import argparse
import csv
from pathlib import Path

from Bio import Align, SeqIO, SwissProt
from Bio.Align import substitution_matrices


def read_sequence(path, accession):
    with path.open() as stream:
        record = SwissProt.read(stream)
    if record.accessions[0] != accession:
        raise ValueError(f"Expected {accession}, got {record.accessions[0]}")
    return record.sequence


def align_sequences(donor, target):
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(donor, target)[0]
    pairs = [(i, j) for i, j in alignment.indices.T if i >= 0 and j >= 0]
    return dict(pairs)


def report_alignment(label, donor, target, positions):
    mapping = align_sequences(donor, target)
    pairs = mapping.items()
    print(label)
    matches = sum(donor[i] == target[j] for i, j in pairs)
    print(f"Identity {matches}/{len(pairs)} ({matches / len(pairs):.1%})")
    print(f"Coverage {len(pairs)}/{len(donor)} donor, {len(pairs)}/{len(target)} target")
    for position in positions:
        i = position - 1
        j = mapping.get(i)
        partner = "gap" if j is None else f"{target[j]}{j + 1}"
        print(f"{donor[i]}{position} -> {partner}")


def inspect_fitness(directory):
    with (directory / "rb_tn_Seq_332.csv").open() as stream:
        row = next(row for row in csv.DictReader(stream) if row["locusId"] == "PP_0258")
    scores = {name: float(score) for name, score in row.items() if name != "locusId" and score}
    with (directory / "updated_sample_table.csv").open() as stream:
        samples = {row["expName"]: row for row in csv.DictReader(stream)}
    print(f"Fitness scores {len(scores)}")
    for name in (min(scores, key=scores.get), max(scores, key=scores.get)):
        print(f"{name} {scores[name]:.3f} {samples[name]['expDescLong']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("donor", type=Path, help="P0ADE6 Swiss-Prot flat file")
    parser.add_argument("matrix_dir", type=Path, help="Directory with the two Borchert et al. CSVs")
    args = parser.parse_args()
    native_path = Path(__file__).resolve().parents[1] / "ygaU-uniprot.txt"
    native = read_sequence(native_path, "Q88R76")
    ec = read_sequence(args.donor, "P0ADE6")
    pa_record = SeqIO.read(Path(__file__).with_name("NP_253865.1.faa"), "fasta")
    if pa_record.id != "NP_253865.1":
        raise ValueError(f"Unexpected PAO1 reference sequence: {pa_record.id}")
    pa = str(pa_record.seq)
    ec_sites = (7, 10, 75, 77, 80)
    report_alignment("E. coli K-12 to KT2440", ec, native, ec_sites)
    ec_to_pa = align_sequences(ec, pa)
    pa_sites = [ec_to_pa[pos - 1] + 1 for pos in ec_sites]
    report_alignment("P. aeruginosa PAO1 to KT2440", pa, native, pa_sites)
    inspect_fitness(args.matrix_dir)
