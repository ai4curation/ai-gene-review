"""Check the assayed sequence, deposited ligands and TreeGrafter ancestry."""
import json
from pathlib import Path
import subprocess


def fetch(url):
    data = subprocess.check_output(["curl", "--fail", "--silent", "--show-error", "--location", "--max-time", "30", url])
    return json.loads(data)


def node_path(value, target, path=()):
    if isinstance(value, dict):
        if "persistent_id" in value:
            path = (*path, value["persistent_id"])
            if path[-1] == target:
                return path
        children = value.values()
    elif isinstance(value, list):
        children = value
    else:
        return None
    for child in children:
        result = node_path(child, target, path)
        if result:
            return result
    return None


if __name__ == "__main__":
    record = Path(__file__).resolve().parents[1] / "AK-uniprot.txt"
    sequence = "".join(record.read_text().split("SQ   SEQUENCE")[1].split("\n", 1)[1].split("//")[0].split())
    me49 = fetch("https://rest.uniprot.org/uniprotkb/A0A125YIJ2.json")["sequence"]["value"]
    print("ME49 length and exact Q9TVW2 interval (one-based):", len(me49), me49.index(sequence) + 1, me49.index(sequence) + len(sequence))
    base = "https://www.ebi.ac.uk/pdbe/api/"
    mapping = fetch(base + "mappings/uniprot/1dgm")["1dgm"]["UniProt"]["Q9TVW2"]
    for segment in mapping["mappings"]:
        print("1DGM chain, UniProt interval, identity:", segment["chain_id"], segment["unp_start"], segment["unp_end"], segment["identity"])
    ligands = fetch(base + "pdb/entry/ligand_monomers/1dgm")["1dgm"]
    print("1DGM chain A ligands:", [item["chem_comp_id"] for item in ligands if item["chain_id"] == "A"])
    tree = fetch("https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR45769")["search"]
    print("PANTHER release:", tree["product"]["version"])
    print("Family root to graft:", " / ".join(node_path(tree["tree_topology"], "PTN002908692")))
