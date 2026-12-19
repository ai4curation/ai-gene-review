"""Compare KT2440 DctA homologs, fitness scores, and PANTHER 19.0 grafts."""

import argparse
import csv
from contextlib import contextmanager
from io import TextIOWrapper
from pathlib import Path
from urllib.request import urlopen

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices

HERE = Path(__file__).resolve().parent
GENES = {"PP_1188": "dctA", "PP_2056": "dctA-II", "PP_2255": "dctA-III"}
DONORS = ("Q9I4F5-v129", "P0A830-v147", "P96603-v148")
REVISION = "f68ee007573255e9ef2fc63385037a79620d983d"
RAW = f"https://raw.githubusercontent.com/fModules/putida-code/{REVISION}/data/raw_data"


@contextmanager
def table(filename, directory):
    raw = (
        (directory / filename).open("rb")
        if directory
        else urlopen(f"{RAW}/{filename}", timeout=60)
    )
    with TextIOWrapper(raw, encoding="utf-8-sig", newline="") as stream:
        yield csv.DictReader(stream)


def fitness(directory):
    conditions = {
        ("Sodium succinate dibasic hexahydrate", "carbon source"),
        ("L-Aspartate", "nitrogen source"),
    }
    with table("updated_sample_table.csv", directory) as rows:
        samples = [
            row
            for row in rows
            if (row["condition_1"], row["expGroup"]) in conditions
            and row["aerobic"] == "Aerobic"
            and not row["condition_2"]
        ]
    if {(s["condition_1"], s["expGroup"]) for s in samples} != conditions:
        raise ValueError("Missing comparison condition")
    with table("rb_tn_Seq_332.csv", directory) as rows:
        scores = {row["locusId"]: row for row in rows if row["locusId"] in GENES}
    for s in samples:
        exp = s["expName"]
        print(
            exp,
            s["condition_1"],
            s["concentration_1"],
            s["units_1"],
            *(scores[locus][exp] for locus in GENES),
            sep="\t",
        )


def protein_comparisons():
    aligner = PairwiseAligner(
        mode="global",
        substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10,
        extend_gap_score=-0.5,
    )
    structural_reference = SeqIO.read(HERE / "O59010-sv1.fasta", "fasta")
    # Native GltPh numbering for the aspartate pocket in PDB 2NWX.
    sites = (276, 278, 314, 355, 359, 394, 397, 398, 401)
    controls = [SeqIO.read(HERE / f"{donor}-uniprot.txt", "swiss") for donor in DONORS]
    targets = [SeqIO.read(HERE.parents[1] / g / f"{g}-uniprot.txt", "swiss") for g in GENES.values()]
    print("Accession", *(f"{structural_reference.seq[i-1]}{i}" for i in sites), sep="\t")
    for protein in [*controls, *targets]:
        aln = aligner.align(structural_reference.seq, protein.seq)[0]
        mapped = []
        for site in sites:
            column = aln.inverse_indices[0][site - 1]
            index = aln.indices[1, column]
            mapped.append("-" if index < 0 else f"{protein.seq[index]}{index + 1}")
        print(protein.id, *mapped, sep="\t")
    for locus, gene in GENES.items():
        target = SeqIO.read(HERE.parents[1] / gene / f"{gene}-uniprot.txt", "swiss")
        for donor in DONORS:
            reference = SeqIO.read(HERE / f"{donor}-uniprot.txt", "swiss")
            aln = aligner.align(target.seq, reference.seq)[0]
            identities = aln.counts().identities
            print(
                locus,
                donor,
                f"{identities}/{aln.length}",
                f"{100 * identities / aln.length:.1f}%",
                sep="\t",
            )


def grafts(database, gaf):
    from ai_gene_review.etl.panther_release import PantherRelease

    tree = PantherRelease(database).tree("PTHR42865")
    with gaf.open() as stream:
        records = [
            line.rstrip("\n").split("\t") for line in stream if not line.startswith("!")
        ]
    for locus, gene in GENES.items():
        with (HERE.parents[1] / gene / f"{gene}-goa.tsv").open() as stream:
            row = next(
                r
                for r in csv.DictReader(stream, delimiter="\t")
                if r["GO TERM"] == "GO:0015141"
            )
        node = row["WITH/FROM"].removeprefix("PANTHER:")
        leaf = tree.an_of[node]
        lineage = [tree.ptn_of[an] for an in tree.lineage(leaf)]
        print(locus, node, tree.nodes[leaf].long_id, " > ".join(lineage), sep="\t")
        for row in records:
            if row[1] in lineage:
                print(row[1], row[3], row[4], row[6], row[7], sep="\t")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--data-dir",
        type=Path,
        help="Local directory containing the two release CSV files",
    )
    parser.add_argument(
        "--panther-db",
        type=Path,
        help="Optional repository PANTHER 19.0 SQLite database",
    )
    parser.add_argument(
        "--ibd-gaf", type=Path, help="IBD.gaf from the 2026-08-28 PANTHER 19.0 snapshot"
    )
    args = parser.parse_args()
    if bool(args.panther_db) != bool(args.ibd_gaf):
        parser.error("Supply both --panther-db and --ibd-gaf for graft tracing")
    fitness(args.data_dir)
    protein_comparisons()
    if args.panther_db:
        grafts(args.panther_db, args.ibd_gaf)
