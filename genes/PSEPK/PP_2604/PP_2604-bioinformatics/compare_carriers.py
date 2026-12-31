"""Reproduce the two carrier alignments and KT2440 sugar-acid fitness comparisons."""
import argparse
import csv
from io import TextIOWrapper
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

HERE = Path(__file__).resolve().parent
GENES = ("PP_2604", "PP_2837")
REVISION = "f68ee007573255e9ef2fc63385037a79620d983d"
DATA = f"https://raw.githubusercontent.com/fModules/putida-code/{REVISION}/data/raw_data"


def print_alignments():
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    donors = [SeqIO.read(HERE / "P0AA78-uniprot.txt", "swiss")]
    donors.extend(SeqIO.parse(HERE / "comparators.fasta", "fasta"))
    for gene in GENES:
        protein = SeqIO.read(HERE.parents[1] / gene / f"{gene}-uniprot.txt", "swiss")
        for donor in donors:
            alignment = aligner.align(protein.seq, donor.seq)[0]
            identical = alignment.counts().identities
            print(f"{gene} {donor.id} {identical}/{alignment.length} ({identical / alignment.length:.1%})")


def rows(filename, local_dir):
    if local_dir:
        with (local_dir / filename).open(encoding="utf-8-sig", newline="") as stream:
            yield from csv.DictReader(stream)
    else:
        with urlopen(f"{DATA}/{filename}", timeout=60) as response:
            yield from csv.DictReader(TextIOWrapper(response, encoding="utf-8-sig", newline=""))


def print_fitness(local_dir):
    samples = [s for s in rows("updated_sample_table.csv", local_dir)
               if s["condition_1"].lower().startswith(("d-glucuronic acid", "d-galacturonic acid"))
               and s["expGroup"] == "carbon source" and not s["condition_2"]]
    loci = (*GENES, "PP_3600")
    matrix = {r["locusId"]: r for r in rows("rb_tn_Seq_332.csv", local_dir) if r["locusId"] in loci}
    if not samples:
        raise ValueError("No matching primary carbon-source samples")
    for s in samples:
        print(s["expName"], s["condition_1"], *(matrix[g][s["expName"]] for g in loci), sep="\t")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, help="Directory containing both pinned CSV files")
    args = parser.parse_args()
    print_alignments()
    print_fitness(args.data_dir)
