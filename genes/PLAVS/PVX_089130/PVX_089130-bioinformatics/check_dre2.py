"""Compare the published yeast ligand sites and resolve the two TreeGrafter annotations."""

import argparse
import csv
import gzip
import re
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from ai_gene_review.etl.panther_release import PantherRelease


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release", type=Path)
    parser.add_argument("treegrafter_gz", type=Path)
    args = parser.parse_args()
    release = PantherRelease(args.release)
    if release.manifest()["release"] != "19.0":
        parser.error("Expected PANTHER 19.0")

    gene_dir = Path(__file__).resolve().parents[1]
    protein = SeqIO.read(gene_dir / "PVX_089130-uniprot.txt", "swiss")
    with (gene_dir / "PVX_089130-goa.tsv").open() as src:
        nodes = {token.split(":")[1] for row in csv.DictReader(src, delimiter="\t")
                 for token in row["WITH/FROM"].split("|") if token.startswith("PANTHER:PTN")}
    donor, = nodes
    family, node = release.locate_node(donor)
    tree = release.tree(family)
    with gzip.open(args.treegrafter_gz, "rt") as source:
        record, = (line.strip().split() for line in source if line.rstrip().endswith(donor))
    if record[0] != f"{family}:{node}":
        raise ValueError("TreeGrafter and the family tree differ on the donor")

    print("# Dre2 donor and ligand-site comparison\n")
    print(f"TreeGrafter donor {donor}: {tree.nodes[node].long_id} ({tree.subfamily_of[node]}).")
    print("TreeGrafter export: " + " ".join(record))
    print(f"{protein.id} in the reference tree: {tree.find_leaf('UniProtKB:' + protein.id) or 'absent'}.")
    ancestors = []
    while node:
        ancestors.append(tree.ptn_of[node])
        node = tree.nodes[node].parent
    print("Donor-to-root path: " + " > ".join(ancestors))

    yeast_leaf = tree.find_leaf("UniProtKB:P36152")
    yeast = release.sequences(family)[tree.nodes[yeast_leaf].long_id]
    sal = str(protein.seq)
    print("\n## Sal-1 sequence\n")
    # This is the canonical yeast spacing, measured from the coordinates in PMID 27672211.
    for label, pattern in [("site A", "C.{10}C..C.C"), ("site B", "C..C.{7}C..C")]:
        hits = [str(m.start()+1) for m in re.finditer("(?=("+pattern+"))", sal)]
        print(f"Matches to yeast {label} spacing ({pattern}) in {protein.id}: {', '.join(hits) or 'none'}.")
    print("\n## Homologous C-terminal region\n")
    print("| Yeast site | Yeast residue | Sal-1 residue |")
    print("|---|---|---|")
    aligner = Align.PairwiseAligner(mode="local", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                   open_gap_score=-10, extend_gap_score=-0.5)
    alignment = aligner.align(yeast, sal)[0]
    coords = dict(zip(*alignment.indices, strict=True))
    for position in (252, 263, 266, 268, 311, 314, 322, 325):
        if yeast[position-1] != "C":
            raise ValueError(f"Yeast residue {position} disagrees with the published sequence")
        index = coords.get(position-1, -1)
        other = f"{sal[index]}{index+1}" if index >= 0 else "gap"
        print(f"| {'A' if position < 300 else 'B'} | C{position} | {other} |")


if __name__ == "__main__":
    main()
