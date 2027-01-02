"""Compare the release-19 placements behind the human MYOT annotations.

Run from the repository root with the PANTHER release database installed:
    uv run python interpro/panther/PTHR10075/placement.py
"""

import csv
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease


def main() -> None:
    release = PantherRelease()
    target = "Q9UBF9"
    for family_id in ("PTHR10075", "PTHR45080"):
        tree = release.tree(family_id)
        if tree is None:
            raise ValueError(f"The release lacks {family_id}")
        for accession in (target, "Q9JIF9", "M0RCF7", "O55005"):
            node = tree.find_leaf(f"UniProtKB:{accession}")
            if node:
                print(family_id, accession, tree.ptn_of[node], tree.subfamily_of[node])
        if family_id == "PTHR10075":
            mouse = tree.find_leaf("UniProtKB:Q9JIF9")
            rat = tree.find_leaf("UniProtKB:M0RCF7")
            if mouse is None or rat is None:
                raise ValueError("The release tree lacks one of the two rodent Myot orthologs")
            ancestor = tree.mrca(mouse, rat)
            members = [tree.leaf(leaf).accession for leaf in tree.leaves_below(ancestor)]
            print("Mouse and rat Myot common ancestor:", tree.ptn_of[ancestor], members)
            branch = tree.an_of["PTN004123273"]
            print("Leaves at PTN004123273:", dict(Counter(
                tree.subfamily_of[leaf] for leaf in tree.leaves_below(branch)
            )))
        else:
            pair = tree.an_of["PTN009176913"]
            print("Leaves at PTN009176913:", [tree.leaf(leaf).accession
                  for leaf in tree.leaves_below(pair)])

    directory = Path(__file__).parent
    with (directory / "PTHR10075-paint.tsv").open() as source:
        rows = csv.DictReader(source, delimiter="\t")
        for row in rows:
            if row["node"] in {"PTN002895062", "PTN002895063"}:
                family, _ = release.locate_node(row["node"])
                print("Imported IBD:", row["node"], row["go_id"], family)


if __name__ == "__main__":
    main()
