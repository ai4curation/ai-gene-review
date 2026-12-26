"""Check the COQ4 motif in Sal-1 and distinguish family membership from a PAINT leaf."""

import argparse
import csv
import re
from pathlib import Path

from Bio import SeqIO
from ai_gene_review.etl.panther_release import PantherRelease


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release_db", type=Path, help="PANTHER19.0.sqlite from the PANTHER release cache")
    args = parser.parse_args()

    gene_dir = Path(__file__).resolve().parent.parent
    record = SeqIO.read(gene_dir / "PVX_091260-uniprot.txt", "swiss")
    sequence = str(record.seq)
    print("# Sal-1 COQ4 sequence and reference-tree checks\n")
    matches = list(re.finditer(r"HD..H.{11}E", sequence))
    print(f"{record.id} has {len(sequence)} residues and {len(matches)} match to HDxxH(x)11E.")
    for match in matches:
        ligands = " ".join(f"{sequence[i]}{i + 1}" for i in (match.start() + n for n in (0, 1, 4, 16)))
        print(f"Motif at residues {match.start() + 1}–{match.end()}: {match.group()} ({ligands}).")

    family_dir = gene_dir.parents[2] / "interpro/panther/PTHR12922"
    tree = PantherRelease(args.release_db).tree("PTHR12922")
    print("\n| UniProt | PTHR12922 subfamily | PANTHER 19.0 reference-tree leaf |")
    print("|---|---|---|")
    with (family_dir / "PTHR12922-entries.csv").open() as stream:
        for row in csv.DictReader(stream):
            accession = row["id"]
            if accession in {record.id, "Q8IIP1"}:
                leaf = tree.find_leaf(f"UniProtKB:{accession}") or "absent"
                print(f"| {accession} | {row['subfamily']} | {leaf} |")


if __name__ == "__main__":
    main()
