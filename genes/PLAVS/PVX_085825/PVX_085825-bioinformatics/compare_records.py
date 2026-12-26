"""Compare the deposited CDS with Sal-1 DHS and resolve its GOA TreeGrafter donor."""

import argparse
import csv
import gzip
from pathlib import Path

from Bio import SeqIO

from ai_gene_review.etl.panther_release import PantherRelease

GENE_DIR = Path(__file__).resolve().parents[1]
GENE = "PVX_085825"


def compare_sequences(ena_file):
    ena = SeqIO.read(ena_file, "embl")
    (cds,) = [feature for feature in ena.features if feature.type == "CDS"]
    dna = cds.extract(ena.seq)
    protein = dna.translate(table=int(cds.qualifiers.get("transl_table", ["1"])[0]), cds=True)
    if str(protein) != cds.qualifiers["translation"][0]:
        raise ValueError("CDS translation disagrees with the deposited protein")
    uniprot = SeqIO.read(GENE_DIR / f"{GENE}-uniprot.txt", "swiss")
    protein_id = cds.qualifiers["protein_id"][0]
    print(f"The {len(dna)} bp CDS of {ena.id} includes the {dna[-3:]} stop codon "
          f"and encodes the {len(protein)} residues of {protein_id}.")
    if protein == uniprot.seq:
        print(f"The complete {protein_id} and {uniprot.id} sequences are identical "
              f"at all {len(protein)} residues.")
    else:
        print(f"The complete {protein_id} ({len(protein)} aa) and {uniprot.id} "
              f"({len(uniprot.seq)} aa) sequences differ.")
    return uniprot.id


def resolve_donor(release, treegrafter_file, accession):
    with (GENE_DIR / f"{GENE}-goa.tsv").open() as handle:
        rows = csv.DictReader(handle, delimiter="\t")
        (donor,) = {token.removeprefix("PANTHER:") for row in rows
                    for token in row["WITH/FROM"].split("|") if token.startswith("PANTHER:")}
    family, node = release.locate_node(donor)
    tree = release.tree(family)
    print(f"{family}:{node} {donor} {tree.nodes[node].long_id}")
    recipient = tree.find_leaf(f"UniProtKB:{accession}")
    print(f"{accession} leaf in {family}: {recipient or 'absent'}.")
    with gzip.open(treegrafter_file, "rt") as handle:
        (row,) = [line.split() for line in handle if line.rstrip().endswith(donor)
                  and line.split()[-1] == donor]
    if row[0] != f"{family}:{node}":
        raise ValueError("TreeGrafter annotation and release tree disagree on the donor node")
    print(" ".join(row))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ena", type=Path, help="ENA AJ549098.2 EMBL flat file")
    parser.add_argument("treegrafter", type=Path, help="2026-08-28 TreeGrafter annotations (.gz)")
    parser.add_argument("release_db", type=Path, help="PANTHER 19.0 release database")
    args = parser.parse_args()
    release = PantherRelease(args.release_db)
    if release.manifest()["release"] != "19.0":
        parser.error("Expected PANTHER release 19.0")
    print("# Sal-1 DHS sequence identity and TreeGrafter donor\n")
    accession = compare_sequences(args.ena)
    print("\n## PANTHER 19.0 donor lookup\n")
    resolve_donor(release, args.treegrafter, accession)


if __name__ == "__main__":
    main()
