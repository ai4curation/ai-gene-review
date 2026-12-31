"""Report the Sal-1 and 3D7 eS1 placements in the indexed PANTHER 19.0 tree."""

import argparse
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release_db", type=Path)
    args = parser.parse_args()
    release = PantherRelease(args.release_db)
    if release.manifest()["release"] != "19.0":
        parser.error("Supply the PANTHER 19.0 release database.")
    family = "PTHR11830"
    tree = release.tree(family)
    print(f"# {family} reference-tree placement in PANTHER 19.0\n")
    for accession in ("A5K7J8", "O97313"):
        node = tree.find_leaf("UniProtKB:" + accession)
        if node is None:
            print(f"{accession} has no accession-matched leaf.")
            continue
        print(f"{accession} is {tree.ptn_of[node]} in {tree.subfamily_of[node]}.")
        path = []
        while node:
            path.append(tree.ptn_of[node])
            node = tree.nodes[node].parent
        print("Leaf to root: " + " > ".join(path))


if __name__ == "__main__":
    main()
