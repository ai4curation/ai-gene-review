"""Compare PP_1400 with assay donors and recover native competitive-fitness scores."""
import argparse
import csv
from pathlib import Path

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("data_dir", type=Path, help="Directory containing the two pinned release CSVs")
data_dir = parser.parse_args().data_dir
target = SeqIO.read(here.parent / "kgtP-uniprot.txt", "swiss")
aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                          open_gap_score=-10, extend_gap_score=-0.5)
for path in sorted(here.glob("*-uniprot.txt")):
    donor = SeqIO.read(path, "swiss")
    alignment = aligner.align(target.seq, donor.seq)[0]
    matches = alignment.counts().identities
    print(f"{donor.id}\t{matches}/{alignment.length}\t{100 * matches / alignment.length:.1f}%")

substrates = {"a-Ketoglutaric acid disodium salt hydrate", "1,5-Pentanediol",
              "Sodium succinate dibasic hexahydrate"}
with (data_dir / "updated_sample_table.csv").open(encoding="utf-8-sig", newline="") as stream:
    samples = [r for r in csv.DictReader(stream) if r["condition_1"] in substrates
               and r["orgId"] == "Putida" and r["expGroup"] == "carbon source"
               and r["concentration_1"] == "10" and r["units_1"] == "mM"]
with (data_dir / "rb_tn_Seq_332.csv").open(encoding="utf-8-sig", newline="") as stream:
    genes = {r["locusId"]: r for r in csv.DictReader(stream) if r["locusId"] in {"PP_1400", "PP_1378"}}
if {s["condition_1"] for s in samples} != substrates:
    raise ValueError("The release is missing one or more comparison substrates.")
print("Experiment\tCarbon source\tPP_1400\tPP_1378")
for sample in samples:
    experiment = sample["expName"]
    print(experiment, sample["condition_1"], genes["PP_1400"][experiment], genes["PP_1378"][experiment], sep="\t")
