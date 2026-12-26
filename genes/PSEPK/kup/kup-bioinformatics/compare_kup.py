"""Compare KT2440 Kup with E. coli Kup and summarize native fitness scores."""
import argparse
import csv
from pathlib import Path

from Bio import SwissProt
from Bio.Align import PairwiseAligner, substitution_matrices


def read_sequence(path, accession):
    with path.open() as stream:
        record = SwissProt.read(stream)
    if record.accessions[0] != accession:
        raise ValueError(f"Expected {accession} in {path}")
    return record.sequence


def compare_sequences(donor):
    target = read_sequence(Path(__file__).resolve().parents[1] / "kup-uniprot.txt", "Q88NK7")
    reference = read_sequence(donor, "P63183")
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"))
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    counts = aligner.align(target, reference)[0].counts()
    paired = counts.identities + counts.mismatches
    print(f"Q88NK7 ({len(target)} aa) and P63183 ({len(reference)} aa) share "
          f"{counts.identities}/{paired} identical aligned residue pairs ({counts.identities / paired:.1%}).")


def summarize_fitness(directory):
    with (directory / "updated_sample_table.csv").open(newline="") as stream:
        conditions = {r["expName"]: r["expDesc"] for r in csv.DictReader(stream)}
    with (directory / "rb_tn_Seq_332.csv").open(newline="") as stream:
        row = next(r for r in csv.DictReader(stream) if r["locusId"] == "PP_1200")
    scores = sorted((float(value), name) for name, value in row.items()
                    if name != "locusId" and value not in {"", "NA"})
    print(f"{len(scores)} PP_1200 fitness scores.")
    for score, name in (scores[0], scores[-1]):
        print(f"{name}: {score:.3f} ({conditions[name]}).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("donor", type=Path, help="P63183 entry version 139 in UniProt flat-file format")
    parser.add_argument("fitness_directory", type=Path, help="Borchert et al. raw_data directory")
    args = parser.parse_args()
    compare_sequences(args.donor)
    summarize_fitness(args.fitness_directory)
