"""Where the members of PANTHER family PTHR24100 sit below PAINT node PTN008605761.

Reads the PANTHER release cache built by `just fetch-panther-release` (run from the
repository root) and the family's PAINT slice, and writes `family_branches.yaml`:
for each child branch of the node, its size, its human and mouse leaves, and which
of the PAINT seeds of each term fall in it.

Usage (from the repository root):
    uv run python genes/human/ICOSLG/ICOSLG-bioinformatics/family_branches.py
"""
from __future__ import annotations

import csv
from pathlib import Path

import yaml

from ai_gene_review.etl.gene_phylo import resolve_seed
from ai_gene_review.etl.panther_release import PantherRelease

FAMILY = "PTHR24100"
NODE = "PTN008605761"
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]


def main() -> None:
    release = PantherRelease()
    tree = release.tree(FAMILY)
    if tree is None:
        raise SystemExit("PANTHER release cache missing: run `just fetch-panther-release`")
    names = {}
    with open(ROOT / "interpro" / "panther" / FAMILY / f"{FAMILY}-entries.csv") as fh:
        for row in csv.DictReader(fh):
            names[row["id"]] = row["name"]
    node_an = tree.an_of[NODE]
    ptn_of = {an: ptn for ptn, an in tree.an_of.items()}
    children = tree.nodes[node_an].children
    all_leaves = set(tree.leaves_below(tree.root))
    below = set(tree.leaves_below(node_an))

    def leaf_doc(an: str) -> dict:
        leaf = tree.leaf(an)
        acc = leaf.accession
        doc = {"organism": leaf.organism, "accession": acc}
        if acc in names:
            doc["name"] = names[acc]
        return doc

    seeds: dict[str, dict[str, list[str]]] = {}
    with open(ROOT / "interpro" / "panther" / FAMILY / f"{FAMILY}-paint.tsv") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if row["node"] != NODE:
                continue
            per_branch: dict[str, list[str]] = {}
            for token in row["seeds"].split("|"):
                leaf_an, _ = resolve_seed(token, tree, release)
                if leaf_an is None:
                    per_branch.setdefault("unresolved", []).append(token)
                    continue
                for child in children:
                    if leaf_an == child or tree.is_ancestor(child, leaf_an):
                        per_branch.setdefault(ptn_of.get(child, child), []).append(token)
            seeds[row["go_id"]] = per_branch

    branches = []
    for child in children:
        leaves = tree.leaves_below(child)
        hm = [leaf_doc(a) for a in leaves if tree.leaf(a).organism in ("HUMAN", "MOUSE")]
        branches.append({
            "node": ptn_of.get(child, child),
            "leaves": len(leaves),
            "human_and_mouse_leaves": sorted(hm, key=lambda d: (d["organism"], d["accession"])),
            "seeds_in_branch": {go: s.get(ptn_of.get(child, child), []) for go, s in seeds.items()},
        })
    out = {
        "family": FAMILY,
        "panther_release": release.manifest().get("release", ""),
        "node": NODE,
        "tree_leaves": len(all_leaves),
        "leaves_below_node": len(below),
        "leaves_outside_node": [leaf_doc(a) for a in sorted(all_leaves - below)],
        "branches": branches,
    }
    (HERE / "family_branches.yaml").write_text(yaml.safe_dump(out, sort_keys=False, width=120))
    print(f"wrote {HERE / 'family_branches.yaml'}")


if __name__ == "__main__":
    main()
