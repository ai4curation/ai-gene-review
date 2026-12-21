"""Compare the aligned pore loops of KT2440 transporters with assayed homologs."""
import argparse
import csv
from pathlib import Path

from Bio import SwissProt
from Bio.Align import PairwiseAligner, substitution_matrices


def sequence(path, accession):
    with path.open() as handle:
        record = SwissProt.read(handle)
    if record.accessions[0] != accession:
        raise ValueError(f"Expected {accession} in {path}")
    return record.sequence


def compare(records):
    # Gly312 in T. maritima CorA is the first residue of the extracellular
    # selectivity filter mapped in PMID:24516146. Everything is aligned to it.
    reference = sequence(records / "Q9WZ31", "Q9WZ31")
    assert reference[311:314] == "GMN"
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"))
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    target_path = Path(__file__).resolve().parents[1] / "PP_2955-uniprot.txt"
    target = sequence(target_path, "Q88IP4")
    print("Accession | Length | Identities/aligned pairs vs PP_2955 | Aligned filter")
    for accession in ["Q88IP4", "Q88LT4", "Q88L50", "Q9WZ31", "P0A2R8", "Q9ZIH2"]:
        seq = target if accession == "Q88IP4" else sequence(records / accession, accession)
        mapped = aligner.align(reference, seq)[0].indices
        indices = [int(mapped[1, list(mapped[0]).index(i)]) for i in range(311, 314)]
        if indices[0] < 0 or indices != list(range(indices[0], indices[0] + 3)):
            raise ValueError(f"Filter mapping is discontinuous for {accession}: {indices}")
        counts = aligner.align(target, seq)[0].counts()
        pairs = counts.identities + counts.mismatches
        print(f"{accession} | {len(seq)} | {counts.identities}/{pairs} | "
              f"{indices[0]+1}-{indices[-1]+1} {seq[indices[0]:indices[-1]+1]}")


def fitness(directory):
    with (directory / "updated_sample_table.csv").open(newline="") as handle:
        conditions = {r["expName"]: r["expDesc"] for r in csv.DictReader(handle)}
    with (directory / "rb_tn_Seq_332.csv").open(newline="") as handle:
        row = next(r for r in csv.DictReader(handle) if r["locusId"] == "PP_2955")
    values = sorted((float(v), name) for name, v in row.items() if name != "locusId" and v not in {"", "NA"})
    print(f"{len(values)} PP_2955 fitness scores.")
    for score, name in (values[0], values[-1]):
        print(f"{name}: {score:.3f} ({conditions[name]}).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("proteins", type=Path, help="UniSave flat files named by accession")
    parser.add_argument("raw_data", type=Path, help="Borchert et al. raw_data directory")
    args = parser.parse_args()
    compare(args.proteins)
    fitness(args.raw_data)
