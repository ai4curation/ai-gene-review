#!/usr/bin/env python3
"""Enumerate the cnidarian leaves of PTHR18966 in the PANTHER tree.

Question
--------
The family review asserts that PANTHER 19.0 places 12 Nematostella vectensis
leaves in this family, that 4 of them descend from the Eumetazoan node
PTN001826301 through the branch PTN008567312, and that the other 8 sit outside
that node and so never receive its terms. That claim decides whether the
requested GO:0098839 IRD covers the right set, so it should not rest on an
ad-hoc query.

Method
------
Reads the family's reconciled tree and leaf map from the PANTHER release bundle
in ``.cache/panther_release/PANTHER19.0.sqlite``. That file is git-ignored
because it is ~1.3 GB, but it is pinned to a release and regenerable with
``just fetch-panther-release``, so this scan is reproducible in the same way the
QuickGO scan beside it is.

The subtree of a node is taken by matching its ``ID=AN...`` NHX annotation and
walking back to the balanced opening parenthesis, so membership is read from the
tree itself rather than from node depth or id ordering.

Two guards, because the first version of this query returned "not under this
node" for every accession including the four that are -- the select columns were
inverted, and the symptom was a leaf count of 0:

* the leaf count under the Eumetazoan node is compared with the independently
  derived ``PTHR18966-tree-nodes.yaml``, and a mismatch aborts;
* the leaves under the cnidarian branch are compared with the branch's own
  declared leaf count there.

Usage
-----
    just fetch-panther-release        # once per machine, ~1.3 GB
    ./fetch_inputs.sh work
    python3 tree_leaf_scan.py work
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sqlite3
import sys
import zlib

import yaml

FAMILY = "PTHR18966"
EUMETAZOA_NODE = "PTN001826301"
CNIDARIAN_BRANCH = "PTN008567312"
# Both defaults are relative to this file, so the documented invocation works
# from the bioinformatics directory without passing paths.
_HERE = pathlib.Path(__file__).resolve().parent
DEFAULT_DB = _HERE.parents[3] / ".cache/panther_release/PANTHER19.0.sqlite"
TREE_NODES = _HERE.parent / "PTHR18966-tree-nodes.yaml"


def subtree_of(tree: str, an: str) -> str | None:
    """The Newick substring for the clade labelled ``ID=<an>``."""
    match = re.search(r"ID=" + an + r"\]", tree)
    if not match:
        return None
    nhx = tree.rfind("[&&NHX", 0, match.end())
    close = tree.rfind(")", 0, nhx)
    depth = 0
    for i in range(close, -1, -1):
        if tree[i] == ")":
            depth += 1
        elif tree[i] == "(":
            depth -= 1
            if depth == 0:
                return tree[i : close + 1]
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("work", nargs="?", default="work", help="work directory from fetch_inputs.sh")
    ap.add_argument("--db", default=str(DEFAULT_DB), help="PANTHER release sqlite")
    ap.add_argument("--tree-nodes", default=str(TREE_NODES), help="derived tree-nodes YAML")
    ap.add_argument("--out", default="tree_leaf_scan.yaml")
    args = ap.parse_args()

    db = pathlib.Path(args.db)
    if not db.exists():
        print(
            f"ERROR: {db} not found. Run `just fetch-panther-release` first "
            "(about 1.3 GB, once per machine).",
            file=sys.stderr,
        )
        return 1

    con = sqlite3.connect(db)
    row = con.execute("select tree from family where family=?", (FAMILY,)).fetchone()
    if row is None:
        print(f"ERROR: {FAMILY} not in {db}", file=sys.stderr)
        return 1
    tree = zlib.decompress(row[0]).decode()

    an_to_acc: dict[str, str] = {}
    acc_to_an: dict[str, str] = {}
    for acc, an in con.execute("select accession,an from leaf where family=?", (FAMILY,)):
        an_to_acc[an] = acc
        acc_to_an[acc] = an
    an_to_ptn: dict[str, str] = {}
    an_to_sf: dict[str, str] = {}
    for ptn, an, sf in con.execute(
        "select ptn,an,subfamily from node where family=?", (FAMILY,)
    ):
        an_to_ptn[an] = ptn
        an_to_sf[an] = sf

    ptn_to_an = {v: k for k, v in an_to_ptn.items()}
    for node in (EUMETAZOA_NODE, CNIDARIAN_BRANCH):
        if node not in ptn_to_an:
            print(f"ERROR: {node} has no AN in {db}", file=sys.stderr)
            return 1

    def leaves_under(ptn: str) -> set[str]:
        sub = subtree_of(tree, ptn_to_an[ptn])
        if sub is None:
            return set()
        return {a for a in re.findall(r"(AN\d+):", sub) if a in an_to_acc}

    eumetazoa_leaves = leaves_under(EUMETAZOA_NODE)
    branch_leaves = leaves_under(CNIDARIAN_BRANCH)

    # Guard: compare against the independently derived extract.
    declared = yaml.safe_load(pathlib.Path(args.tree_nodes).read_text())
    if not isinstance(declared, dict) or "nodes" not in declared:
        print(
            f"ERROR: {args.tree_nodes} is not a tree-nodes extract; "
            "regenerate it with `just phylo-family PTHR18966`",
            file=sys.stderr,
        )
        return 1
    nodes = {n["node"]: n for n in declared["nodes"]}
    if EUMETAZOA_NODE not in nodes:
        print(f"ERROR: {EUMETAZOA_NODE} absent from {args.tree_nodes}", file=sys.stderr)
        return 1
    want_eum = nodes[EUMETAZOA_NODE]["leaves"]
    want_branch = next(
        b["leaves"]
        for b in nodes[EUMETAZOA_NODE]["branches"]
        if b["node"] == CNIDARIAN_BRANCH
    )
    if len(eumetazoa_leaves) != want_eum or len(branch_leaves) != want_branch:
        print(
            f"ERROR: tree parse disagrees with {args.tree_nodes} -- "
            f"{EUMETAZOA_NODE} {len(eumetazoa_leaves)} vs {want_eum}, "
            f"{CNIDARIAN_BRANCH} {len(branch_leaves)} vs {want_branch}",
            file=sys.stderr,
        )
        return 1

    meta: dict[str, str] = {}
    for line in (pathlib.Path(args.work) / "cnidarian.tsv").read_text().splitlines()[1:]:
        if line.strip():
            fields = line.split("\t")
            meta[fields[0]] = fields[3]

    leaves = []
    for acc, organism in sorted(meta.items()):
        an = acc_to_an.get(acc)
        if an is None:
            continue
        leaves.append(
            {
                "accession": acc,
                "organism": organism,
                "an": an,
                "ptn": an_to_ptn.get(an),
                "subfamily": an_to_sf.get(an) or None,
                "under_eumetazoan_node": an in eumetazoa_leaves,
                "under_cnidarian_branch": an in branch_leaves,
            }
        )

    inside = [leaf for leaf in leaves if leaf["under_eumetazoan_node"]]
    outside = [leaf for leaf in leaves if not leaf["under_eumetazoan_node"]]
    by_sf: dict[str, int] = {}
    for leaf in outside:
        by_sf[leaf["subfamily"] or "(none)"] = by_sf.get(leaf["subfamily"] or "(none)", 0) + 1

    out = {
        "family": FAMILY,
        "panther_release": declared.get("panther_release"),
        "source": f"{db} (git-ignored; regenerate with `just fetch-panther-release`)",
        "counts": {
            "cnidarian_entries_in_uniprot": len(meta),
            "of_those_that_are_panther_tree_leaves": len(leaves),
            "not_tree_leaves_iea_only": len(meta) - len(leaves),
            "under_eumetazoan_node": len(inside),
            "outside_eumetazoan_node": len(outside),
            "outside_by_subfamily": by_sf,
        },
        "guards": {
            "leaves_under_eumetazoan_node": len(eumetazoa_leaves),
            "declared_in_tree_nodes_yaml": want_eum,
            "leaves_under_cnidarian_branch": len(branch_leaves),
            "declared_for_branch": want_branch,
        },
        "leaves": leaves,
    }
    pathlib.Path(args.out).write_text(
        yaml.safe_dump(out, sort_keys=False, default_flow_style=False, width=100)
    )

    print(f"cnidarian UniProt entries       {len(meta)}")
    print(f"  PANTHER tree leaves           {len(leaves)}")
    print(f"  not tree leaves (IEA only)    {len(meta) - len(leaves)}")
    print(f"  under {EUMETAZOA_NODE}       {len(inside)}")
    print(f"  outside it                    {len(outside)}  {by_sf}")
    print(f"guards ok: {len(eumetazoa_leaves)}=={want_eum}, {len(branch_leaves)}=={want_branch}")
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
