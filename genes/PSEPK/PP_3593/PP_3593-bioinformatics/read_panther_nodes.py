"""Print the source nodes and their GO-slim terms from the two PANTHER trees."""
import json
import subprocess

NODES = {"PTHR30133": "PTN000765010", "PTHR30614": "PTN002024090"}


def descendants(node):
    yield node
    children = node.get("children", {}).get("annotation_node", [])
    if isinstance(children, dict):
        children = [children]
    for child in children:
        yield from descendants(child)


def main():
    for family, node_id in NODES.items():
        url = f"https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family={family}"
        response = subprocess.check_output(["curl", "--fail", "--silent", "--show-error",
                                            "--location", "--max-time", "45", url])
        root = json.loads(response)["search"]["tree_topology"]["annotation_node"]
        node, = (n for n in descendants(root) if n["persistent_id"] == node_id)
        print(node_id, node["sf_id"], node["species"], node["event_type"])
        for key in ("PANTHER_GO_SLIM_CC", "PANTHER_GO_SLIM_BP"):
            if key in node:
                print(node[key])


if __name__ == "__main__":
    main()
