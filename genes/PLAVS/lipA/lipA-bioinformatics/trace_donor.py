"""Locate the Sal-1 LipA graft donor and its PAINT assertions in PANTHER 19.0."""
import argparse
import csv
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release_db", type=Path)
    args = parser.parse_args()
    release = PantherRelease(args.release_db)
    if release.manifest()["release"] != "19.0":
        parser.error("Supply the PANTHER 19.0 release database")
    folder = Path(__file__).resolve().parents[1]
    with (folder / "lipA-goa.tsv").open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    target, = {r["GENE PRODUCT ID"] for r in rows}
    donor, = {s.split(":", 1)[1] for r in rows for s in r["WITH/FROM"].split("|")
              if s.startswith("PANTHER:PTN")}
    family, leaf = release.locate_node(donor)
    tree = release.tree(family)
    print(f"# {family} donor placement in PANTHER 19.0\n")
    print(f"{donor} identifies {tree.nodes[leaf].long_id} in {tree.subfamily_of[leaf]}.")
    print(f'{target} accession-matched reference leaf: {tree.find_leaf("UniProtKB:" + target) or "absent"}.')
    ancestors = []
    while leaf:
        ancestors.append(tree.ptn_of[leaf])
        leaf = tree.nodes[leaf].parent
    print("Donor path to root: " + " > ".join(ancestors))
    paint = folder.parents[2] / "interpro/panther" / family / f"{family}-paint.tsv"
    with paint.open() as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["node"] in ancestors and row["evidence"] == "IBD" and row["negated"] == "false":
                print(f"{row['node']} carries {row['go_id']} (IBD).")


if __name__ == "__main__":
    main()
