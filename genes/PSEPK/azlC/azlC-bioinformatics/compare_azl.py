"""Compare the two KT2440 subunits to characterized exporters and paired nutrient phenotypes."""
import argparse
import csv
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

from Bio.Align import PairwiseAligner, substitution_matrices

PAIRS = {
    "Q88KA5": ("P76630", "O07942", "Q9I276"),
    "Q88KA6": ("P43667", "O07923"),
}
NITROGEN = {"L-Valine (N)", "L-Leucine (N)", "L-Isoleucine (N)", "L-Histidine (N)"}


def read_sequence(accession, cache):
    local = cache / f"{accession}.fasta" if cache else None
    if local and local.is_file():
        fasta = local.read_text()
    else:
        with urlopen(f"https://rest.uniprot.org/uniprotkb/{accession}.fasta", timeout=30) as response:
            fasta = response.read().decode()
    lines = fasta.splitlines()
    if len(lines) < 2 or lines[0].split("|")[1] != accession:
        raise ValueError(f"Unexpected FASTA record for {accession}")
    return "".join(lines[1:])


def compare_sequences(cache):
    aligner = PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    accessions = sorted(set(PAIRS) | {a for donors in PAIRS.values() for a in donors})
    sequences = {a: read_sequence(a, cache) for a in accessions}
    for accession, sequence in sequences.items():
        print(accession, len(sequence), sha256(sequence.encode()).hexdigest())
    for native, donors in PAIRS.items():
        for donor in donors:
            alignment = aligner.align(sequences[native], sequences[donor])[0]
            counts = alignment.counts()
            paired = counts.identities + counts.mismatches
            print(f"{native} vs {donor}: {counts.identities}/{paired} identical aligned residue pairs "
                  f"({100 * counts.identities / paired:.1f}%), covering {paired}/{len(sequences[native])} native residues.")


def compare_fitness(directory):
    with (directory / "updated_sample_table.csv").open(newline="") as stream:
        samples = [(r["expName"], r["expDesc"]) for r in csv.DictReader(stream)
                   if r["setName"] == "Putida_ML5_set27" and r["expDesc"] in NITROGEN]
    with (directory / "rb_tn_Seq_332.csv").open(newline="") as stream:
        scores = {r["locusId"]: r for r in csv.DictReader(stream) if r["locusId"] in {"PP_2384", "PP_2385"}}
    for condition in sorted(NITROGEN):
        replicates = sorted(sample for sample, label in samples if label == condition)
        if len(replicates) != 2:
            raise ValueError(f"Expected two replicates for {condition}")
        for sample in replicates:
            print(f"| {condition} | {sample} | {float(scores['PP_2384'][sample]):.3f} "
                  f"| {float(scores['PP_2385'][sample]):.3f} |")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw_data", type=Path, help="The published putida-code/data/raw_data directory")
    parser.add_argument("--fasta-cache", type=Path)
    args = parser.parse_args()
    compare_sequences(args.fasta_cache)
    compare_fitness(args.raw_data)
