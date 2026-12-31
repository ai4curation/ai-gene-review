"""Compare PP_3391 with AB4 TtuB and check the Borchert sample metadata."""
import argparse
import csv
from io import TextIOWrapper
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

HERE = Path(__file__).resolve().parent
REVISION = "f68ee007573255e9ef2fc63385037a79620d983d"
SAMPLES = f"https://raw.githubusercontent.com/fModules/putida-code/{REVISION}/data/raw_data/updated_sample_table.csv"


def alignment():
    native = SeqIO.read(HERE.parent / "PP_3391-uniprot.txt", "swiss")
    donor = SeqIO.read(HERE / "Q44470-v97-uniprot.txt", "swiss")
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    result = aligner.align(native.seq, donor.seq)[0]
    identical = result.counts().identities
    columns = result.length
    print(f"{native.id} vs {donor.id}: {identical}/{columns} identical ({identical / columns:.1%})")


def check_conditions(stream):
    samples = list(csv.DictReader(stream))
    if not samples:
        raise ValueError("Empty sample table")
    fields = ("condition_1", "condition_2", "expDesc", "expDescLong", "condition")
    matches = []
    for sample in samples:
        labels = " ".join(sample[field] for field in fields).casefold()
        if "tartrat" in labels or "tartaric" in labels:
            matches.append(sample["expName"])
    print(f"Tartrate or tartaric acid in sample labels: {len(matches)}/{len(samples)}")
    for name in matches:
        print(name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=Path, help="Local copy of updated_sample_table.csv")
    args = parser.parse_args()
    alignment()
    if args.samples:
        with args.samples.open(encoding="utf-8-sig", newline="") as stream:
            check_conditions(stream)
    else:
        with urlopen(SAMPLES, timeout=60) as response:
            check_conditions(TextIOWrapper(response, encoding="utf-8-sig", newline=""))
