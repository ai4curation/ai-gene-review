"""Print the release-19 PTHR43372 catalytic-site table to standard output."""

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

import yaml
from ai_gene_review.etl.gene_phylo import FamilyAlignment, column_of_position
from ai_gene_review.etl.panther_release import PantherRelease


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ibd", type=Path, help="Also count family assertions in this PAINT IBD.gaf")
    args = parser.parse_args()
    directory = Path(__file__).resolve().parents[1]
    family = directory.name
    review = yaml.safe_load((directory / f"{family}-review.yaml").read_text())
    site = next(s for s in review["residue_sites"] if s["site_id"] == "amidase_catalytic_triad")
    release = PantherRelease()
    if release.manifest()["release"] != "19.0":
        raise ValueError("Use the PANTHER 19.0 database")
    tree = release.tree(family)
    if tree is None:
        raise ValueError(f"Missing release tree for {family}")
    alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
    anchor_id = site["anchor"]["id"]
    anchor = tree.find_leaf(anchor_id)
    if anchor is None or not (sequence := alignment.sequence(anchor)) or not (embedding := alignment.embedding(anchor)):
        raise ValueError(f"No full sequence and alignment for {anchor_id}")

    columns = []
    labels = []
    for residue in site["residues"]:
        position = residue["position"]
        observed = sequence[position - 1]
        column = column_of_position(embedding, position)
        if observed not in residue["expected"] or column is None or not embedding[column][1]:
            raise ValueError(f"Cannot map {anchor_id} position {position} unambiguously")
        columns.append(column)
        labels.append(f"{observed}{position}")

    rows = []
    for node in tree.nodes:
        if tree.is_leaf(node):
            leaf = tree.leaf(node)
            pattern = "".join(alignment.rows[node][col] for col in columns)
            rows.append((tree.subfamily_of[node], leaf.organism, leaf.accession, pattern, tree.ptn_of[node]))
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    anchor_acc = anchor_id.split(":")[-1]
    writer.writerow(["subfamily", "species", "accession", "_".join([anchor_acc, *labels]), "leaf_node"])
    writer.writerows(sorted(rows))
    print("Columns (1-based):", *(c + 1 for c in columns), file=sys.stderr)
    print("Leaf patterns:", dict(sorted(Counter(row[3] for row in rows).items())), file=sys.stderr)

    if args.ibd:
        nodes = set(tree.ptn_of.values())
        with args.ibd.open() as handle:
            hits = sum(row[1] in nodes for row in csv.reader(handle, delimiter="\t")
                       if row and row[0] == "PANTHER")
        print(f"{len(nodes)} persistent nodes, {hits} matching PAINT rows", file=sys.stderr)


if __name__ == "__main__":
    main()
