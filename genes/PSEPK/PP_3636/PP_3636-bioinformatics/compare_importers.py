"""Compare the KT2440 importer subunits with paralogs and ligand-defined receptors.

Run with the project Python environment. The optional --record-dir supplies
UniProt text records named ACCESSION.txt in place of the two web requests.
"""
import argparse
import csv
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def sequence(accession, gene=None, record_dir=None):
    if gene:
        genes = Path(__file__).resolve().parents[2]
        text = (genes / gene / f"{gene}-uniprot.txt").read_text()
    elif record_dir:
        text = (record_dir / f"{accession}.txt").read_text()
    else:
        with urlopen(f"https://rest.uniprot.org/uniprotkb/{accession}.txt", timeout=30) as response:
            text = response.read().decode()
    record = SeqIO.read(StringIO(text), "swiss")
    if record.id != accession:
        raise ValueError(f"Expected {accession}, read {record.id}")
    return record.seq


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record-dir", type=Path)
    parser.add_argument("--fitness-dir", type=Path, help="Also inspect the published KT2440 sample and fitness CSV files")
    args = parser.parse_args()
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    comparisons = {
        ("PP_3635", "Q88GT3"): [("tauC", "Q88RA2"), ("ssuC", "Q88R94")],
        ("PP_3636", "Q88GT2"): [("tauA", "Q88RA0"), ("ssuA", "Q88R96"),
                                  (None, "Q55460"), (None, "P73452")],
    }
    print("Query", "Comparator", "Identities", "Alignment columns", sep="\t")
    for (gene, accession), partners in comparisons.items():
        query = sequence(accession, gene)
        for partner, other_accession in partners:
            other = sequence(other_accession, partner, args.record_dir)
            alignment = aligner.align(query, other)[0]
            print(accession, other_accession, alignment.counts().identities, alignment.shape[1], sep="\t")

    if args.fitness_dir:
        with (args.fitness_dir / "updated_sample_table.csv").open(encoding="utf-8-sig") as stream:
            samples = [r["expName"] for r in csv.DictReader(stream) if r["expGroup"] == "nitrogen source"
                       and r["condition_1"] == "Sodium nitrate" and not r["condition_2"]]
        if not samples:
            raise ValueError("No sodium nitrate nitrogen-source experiments in sample table")
        print("Locus", *samples, sep="\t")
        with (args.fitness_dir / "rb_tn_Seq_332.csv").open(encoding="utf-8-sig") as stream:
            for row in csv.DictReader(stream):
                if row["locusId"] in {"PP_3635", "PP_3636", "PP_3637"}:
                    print(row["locusId"], *(row[s] for s in samples), sep="\t")


if __name__ == "__main__":
    main()
