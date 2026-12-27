"""Regenerate the shared Nep1 graft record from the PANTHER tree and dated PAINT GAF."""
import csv
from datetime import date
from pathlib import Path

import requests
import yaml

TREE_URL = "https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR12636"
PAINT_URL = "https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf"
GENE = Path(__file__).resolve().parents[1]


def children(node):
    nodes = node.get("children", {}).get("annotation_node", [])
    return [nodes] if isinstance(nodes, dict) else nodes


def graft_paths(node, targets, ancestors=()):
    path = (*ancestors, node)
    if node["persistent_id"] in targets:
        yield path
    for child in children(node):
        yield from graft_paths(child, targets, path)


def main():

    grafts = set()
    for gene in ("cgd4_2830", "cgd4_2840"):
        with (GENE.parent / gene / f"{gene}-goa.tsv").open() as stream:
            for row in csv.DictReader(stream, delimiter="\t"):
                for source in row["WITH/FROM"].split("|"):
                    if source.startswith("PANTHER:PTN"):
                        grafts.add(source.removeprefix("PANTHER:"))
    response = requests.get(TREE_URL, timeout=45)
    response.raise_for_status()
    tree = response.json()["search"]
    nodes = {}
    for path in graft_paths(tree["tree_topology"]["annotation_node"], grafts):
        for node in path:
            entry = {"node": node["persistent_id"]}
            if node.get("species"):
                entry["taxon"] = node["species"]
            entry.update(event=node["event_type"], subfamily=node["prop_sf_id"])
            if entry["node"] in grafts and entry["event"] == "DUPLICATION":
                entry["children"] = [
                    {"node": c["persistent_id"], "organism": c["organism"], "gene": c["gene_id"]}
                    for c in children(node)
                ]
            nodes[entry["node"]] = entry
    if not grafts or not grafts.issubset(nodes):
        raise ValueError(f"Tree is missing expected grafts: {grafts - nodes.keys()}")
    gains = []
    with requests.get(PAINT_URL, stream=True, timeout=75) as gaf:
        gaf.raise_for_status()
        for line in gaf.iter_lines(chunk_size=1024 * 1024):
            if not line or line.startswith(b"!"):
                continue
            fields = line.decode().split("\t")
            if fields[1] not in nodes:
                continue
            if fields[3] or fields[6] != "IBD":
                raise ValueError(f"Inspect lineage exception before regeneration: {fields[:8]}")
            gains.append(dict(node=fields[1], term=fields[4], evidence=fields[6],
                              donors=fields[7].split("|"), date=fields[13]))
    if not gains:
        raise ValueError("PAINT release returned no ancestral gains for these paths")
    today = date.today().isoformat()
    records = [
        dict(source="PANTHER Tree Viewer", record_id="PTHR12636", source_url=TREE_URL,
             retrieved_on=today, version=tree["product"]["version"], lineage=list(nodes.values())),
        dict(source="PAINT ancestral annotations", record_id="PTHR12636", source_url=PAINT_URL,
             retrieved_on=today, release="19.0", gains=gains),
    ]
    result = dict(version_note="Tree topology and ancestral annotations are released separately. "
                  "Join the PANTHER tree to the dated PAINT 19.0 GAF by persistent node ID.",
                  records=records)
    (GENE / "cgd4_2830-lineage.yaml").write_text(yaml.safe_dump(result, sort_keys=False))


if __name__ == "__main__":
    main()
