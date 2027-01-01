"""Report the KT2440 HutW graft relative to experimental seeds in PANTHER 19."""

import argparse
from pathlib import Path

from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", nargs="?", type=Path, default=DEFAULT_DB)
    release = PantherRelease(parser.parse_args().database)
    family = "PTHR47737"
    tree = release.tree(family)
    if tree is None:
        raise ValueError(f"Missing {family} tree")
    if release.manifest()["release"] != "19.0":
        raise ValueError("Expected PANTHER 19.0")
    graft = tree.an_of["PTN002524332"]
    cbcw = tree.find_leaf("UniProtKB:Q9HTI7")
    prow = tree.find_leaf("UniProtKB:P14176")
    ancestor = tree.mrca(cbcw, prow)
    print("Graft lineage:", " > ".join(tree.ptn_of[node] for node in tree.lineage(graft)))
    print("ProW and CbcW common ancestor:", tree.ptn_of[ancestor])
    print("Graft inside their clade:", tree.is_ancestor(ancestor, graft))
    print("CbcW path from graft:", " > ".join(tree.ptn_of[node] for node in tree.path(graft, cbcw)))
    print("Leaves below graft:", ", ".join(tree.leaf(node).accession for node in tree.leaves_below(graft)))
    print("Q88H06 present as a reference leaf:", tree.find_leaf("UniProtKB:Q88H06") is not None)


if __name__ == "__main__":
    main()
