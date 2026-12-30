"""Check whether the PTHR10041 enzyme-activator gain is ancestral to LRCOL1."""

import argparse
import csv
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path, help="PANTHER 19.0 SQLite release")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[4]
    family = "PTHR10041"
    source = root / "interpro/panther" / family / f"{family}-paint.tsv"
    with source.open() as stream:
        gains = [row for row in csv.DictReader(stream, delimiter="\t")
                 if row["go_id"] == "GO:0008047" and row["evidence"] == "IBD"
                 and row["negated"] == "false"]
    tree = PantherRelease(args.database).tree(family)
    if tree is None or len(gains) != 1:
        raise ValueError(f"Expected {family} and one enzyme-activator gain")
    gain = gains[0]
    print("Gain", gain["node"], gain["go_id"], sep="\t")
    print("Protein or seed", "Leaf", "Below gain", sep="\t")
    for entity in ["UniProtKB:A6NCL2", "UniProtKB:P04118", *gain["seeds"].split("|")]:
        leaf = tree.find_leaf(entity)
        if leaf is None:
            raise ValueError(f"No family leaf for {entity}")
        below = tree.is_ancestor(tree.an_of[gain["node"]], leaf)
        print(entity, tree.ptn_of[leaf], "yes" if below else "no", sep="\t")


if __name__ == "__main__":
    main()
