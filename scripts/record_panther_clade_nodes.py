"""Record the leaf sets of PANTHER tree nodes in tests/input/panther_clade_nodes.yaml.

The repo's tree loader refuses a tree from any release but the pinned one, so while the
PANTHER API serves a newer release the ``family.clade_nodes`` check in ``validate-modules``
only warns. This fixture is what ``tests/test_module_clade_nodes.py`` checks those nodes
against meanwhile. Each entry is ``FAMILY:NODE`` or ``FAMILY:NODE:sibling``; a sibling is a
clade no module declares, recorded so that a member placed outside its clade can be seen.

Usage (from the repository root; needs network)::

    uv run python scripts/record_panther_clade_nodes.py \
        PTHR34040:PTN002145799 PTHR34040:PTN008660574:sibling \
        PTHR30435:PTN001252392 PTHR30435:PTN001252425:sibling
"""

from __future__ import annotations

import argparse
import datetime
from pathlib import Path
from typing import Any

import requests
import yaml

from ai_gene_review.etl.panther_trees import TREE_URL, _children, served_release

FIXTURE = Path("tests/input/panther_clade_nodes.yaml")
HEADER = (
    "# Leaf sets of PANTHER tree nodes, as read from the PANTHER treeinfo service by\n"
    "# scripts/record_panther_clade_nodes.py. `declared` clades are the clade_nodes modules use;\n"
    "# `sibling` clades are recorded so a member outside its clade can be detected.\n"
)


def find(node: dict, identifier: str) -> dict | None:
    """The tree node with this persistent id, or None."""
    if node.get("persistent_id") == identifier:
        return node
    return next((found for child in _children(node) if (found := find(child, identifier))), None)


def leaves(node: dict) -> list[dict]:
    """The leaf nodes at or below ``node``."""
    children = _children(node)
    return [node] if not children else [leaf for child in children for leaf in leaves(child)]


def accession(leaf: dict) -> str:
    """The UniProt accession in a leaf's ``node_name`` (``ORG|DB=id|UniProtKB=ACC``), or ''.

    >>> accession({"node_name": "ECOLI|EcoGene=EG1|UniProtKB=P0AC07"})
    'P0AC07'
    """
    tokens = leaf.get("node_name", "").split("|")
    return next((t.split("=", 1)[1] for t in tokens if t.startswith("UniProtKB=")), "")


def record(family: str, node: str, role: str, payload: dict[str, Any]) -> dict[str, Any]:
    """One fixture entry for ``node`` of ``family`` from a treeinfo response."""
    found = find(payload["search"]["tree_topology"]["annotation_node"], node)
    if found is None:
        raise SystemExit(f"{node} is not a node of the tree served for {family}")
    return {
        "family": family,
        "node": node,
        "role": role,
        "panther_release": served_release(payload),
        "event": found.get("event_type"),
        "taxon": found.get("species"),
        "leaves": [
            {
                "leaf": leaf["persistent_id"],
                "uniprot": accession(leaf),
                "subfamily": leaf.get("prop_sf_id", ""),
                "organism": leaf.get("organism", ""),
            }
            for leaf in leaves(found)
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("clades", nargs="+", help="FAMILY:NODE or FAMILY:NODE:sibling")
    args = parser.parse_args(argv)
    payloads: dict[str, dict] = {}
    clades = []
    for spec in args.clades:
        family, node, *rest = spec.split(":")
        if family not in payloads:
            response = requests.get(
                TREE_URL, params={"family": family}, headers={"User-Agent": "module-clade-fixture"}, timeout=300
            )
            response.raise_for_status()
            payloads[family] = response.json()
        clades.append(record(family, node, rest[0] if rest else "declared", payloads[family]))
    document = {
        "source": "PANTHER treeinfo service (pantherdb.org/services/oai/pantherdb/treeinfo)",
        "read": datetime.datetime.now(tz=datetime.UTC).date().isoformat(),
        "clades": clades,
    }
    FIXTURE.write_text(HEADER + yaml.safe_dump(document, sort_keys=False, width=120))
    for clade in clades:
        print(clade["family"], clade["node"], clade["role"], clade["panther_release"], len(clade["leaves"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
