"""Inspect the PANTHER family underlying the PP_3223 TreeGrafter annotations."""
import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen

FAMILY = "PTHR30290"
TARGET = "PTN009110297"
COMPARATORS = {"P77348", "P23843"}


def traverse(node):
    yield node
    children = node.get("children", {}).get("annotation_node", [])
    if isinstance(children, dict):
        children = [children]
    for child in children:
        yield from traverse(child)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tree", type=Path, help="Local treeinfo JSON for PTHR30290")
    args = parser.parse_args()
    if args.tree:
        with args.tree.open() as stream:
            content = json.load(stream)
    else:
        url = f"https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family={FAMILY}"
        request = Request(url, headers={"Accept": "application/json"})
        with urlopen(request, timeout=60) as stream:
            content = json.load(stream)
    search = content["search"]
    root = search["tree_topology"]["annotation_node"]
    node = next(n for n in traverse(root) if n["persistent_id"] == TARGET)
    print("PANTHER release", search["product"]["version"])
    print(TARGET, node["tree_node_type"], node["event_type"], node["taxonomic_range"], sep="\t")
    print(node["sf_name"])
    for aspect in ("MF", "BP"):
        print(node.get("PANTHER_GO_SLIM_" + aspect, ""))
    leaves = [n for n in traverse(node) if "node_name" in n]
    print("Descendant leaves", len(leaves))
    for leaf in leaves:
        name = leaf["node_name"]
        if name.rsplit("UniProtKB=", 1)[-1] in COMPARATORS:
            print(leaf["persistent_id"], name, sep="\t")


if __name__ == "__main__":
    main()
