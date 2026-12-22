"""Trace the GOA TreeGrafter placement through the PANTHER 19.0 reference tree."""
import argparse
import csv
from pathlib import Path

from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease

GENE = Path(__file__).resolve().parents[1]
ROOT = GENE.parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)
    release = PantherRelease(parser.parse_args().db)
    if release.manifest()["release"] != "19.0":
        raise ValueError("Use the PANTHER 19.0 release index")
    with (GENE / "ERG2-goa.tsv").open() as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    graft_ids = {row["WITH/FROM"] for row in rows if row["REFERENCE"] == "GO_REF:0000118"}
    graft_id, = graft_ids
    family, graft = release.locate_node(graft_id)
    tree = release.tree(family)
    print("Family", family, "graft", graft_id, "PAINT IBA rows",
          sum(row["GO EVIDENCE CODE"] == "IBA" for row in rows))
    target = rows[0]["GENE PRODUCT ID"]
    print(f"{target} reference leaf:", tree.find_leaf(f"UniProtKB:{target}") or "absent")
    for ancestor in tree.lineage(graft):
        node = tree.nodes[ancestor]
        print(ancestor, tree.ptn_of[ancestor], node.taxon, node.event)
    print("leaves")
    for leaf in tree.leaves_below(graft):
        print(tree.ptn_of[leaf], tree.nodes[leaf].long_id)
    table = ROOT / "interpro" / "panther" / family / f"{family}-paint.tsv"
    with table.open() as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            if row["go_id"] in {"GO:0000247", "GO:0006696", "GO:0005783", "GO:0038023"}:
                ancestral = tree.is_ancestor(tree.an_of[row["node"]], graft)
                print(row["node"], row["go_id"], row["evidence"], row["date"],
                      "on graft lineage" if ancestral else "outside graft lineage")


if __name__ == "__main__":
    main()
