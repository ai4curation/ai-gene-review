"""Report the PTHR10868 TreeGrafter reference node cited for CBS 138 Erg2."""

import argparse
from pathlib import Path

from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help="PANTHER release index")
    release = PantherRelease(parser.parse_args().db)
    family = "PTHR10868"
    tree = release.tree(family)
    if tree is None:
        raise SystemExit(f"{family} is absent from the supplied index")

    graft = tree.an_of["PTN000788444"]
    query = tree.find_leaf("UniProtKB:Q6FKL1")
    print(f"PANTHER {release.manifest()['release']} {family}")
    print("Q6FKL1 reference leaf:", tree.ptn_of[query] if query else "absent")
    print("Root to graft:")
    for ancestor in tree.lineage(graft):
        node = tree.nodes[ancestor]
        print(tree.ptn_of[ancestor], node.event, node.taxon)
    print("Children of", tree.ptn_of[graft])
    for child in tree.nodes[graft].children:
        node = tree.nodes[child]
        print(tree.ptn_of[child], node.event, node.long_id or node.taxon)


if __name__ == "__main__":
    main()
