"""Identify the GUF1 TreeGrafter donor and the scope of its inherited assertions."""

import argparse
import csv
import gzip
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release_db", type=Path)
    parser.add_argument("treegrafter_gz", type=Path)
    args = parser.parse_args()
    release = PantherRelease(args.release_db)
    if release.manifest()["release"] != "19.0":
        parser.error("Use the PANTHER 19.0 release")
    gene_dir = Path(__file__).resolve().parents[1]
    with (gene_dir / "PVX_099025-goa.tsv").open() as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    accession, = {r["GENE PRODUCT ID"] for r in rows}
    donor, = {v.removeprefix("PANTHER:") for r in rows for v in r["WITH/FROM"].split("|")
              if v.startswith("PANTHER:PTN")}
    family, leaf = release.locate_node(donor)
    tree = release.tree(family)
    with gzip.open(args.treegrafter_gz, "rt") as stream:
        fields, = (line.split() for line in stream if line.rstrip().endswith(donor))
    if fields[0] != f"{family}:{leaf}" or fields[-1] != donor:
        raise ValueError("TreeGrafter and reference release give different donor identifiers")
    print("# GUF1 donor and ancestor assertions\n")
    print(f"{donor} identifies {tree.nodes[leaf].long_id} in {tree.subfamily_of[leaf]}.")
    print("TreeGrafter export: " + " ".join(fields))
    print(f"{accession} reference-tree leaf: {tree.find_leaf('UniProtKB:' + accession) or 'absent'}.")
    ancestors = []
    while leaf:
        ancestors.append(tree.ptn_of[leaf])
        leaf = tree.nodes[leaf].parent
    print("Leaf to root: " + " > ".join(ancestors))
    paint = gene_dir.parents[2] / "interpro/panther" / family / f"{family}-paint.tsv"
    with paint.open() as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            if row["node"] in ancestors and row["evidence"] == "IBD" and row["negated"] == "false":
                print(f"{row['node']} carries {row['go_id']} (IBD).")


if __name__ == "__main__":
    main()
