"""Extract the two TreeGrafter donor leaves and KT2440 nitrogen-source fitness scores."""
import argparse
import csv
import json
from io import TextIOWrapper
from pathlib import Path
from urllib.request import urlopen

DATA = "https://raw.githubusercontent.com/fModules/putida-code/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data"
GENES = ("PP_1139", "PP_1140", "PP_1141")
CONDITIONS = {"L-Leucine", "L-Isoleucine", "L-Valine", "L-Phenylalanine", "L-Alanine", "D-Alanine"}
NODES = {"PTHR11795": "PTN002273395", "PTHR30482": "PTN002412039"}


def rows(name, folder):
    if folder:
        with (folder / name).open(encoding="utf-8-sig", newline="") as stream:
            yield from csv.DictReader(stream)
    else:
        with urlopen(f"{DATA}/{name}", timeout=60) as response:
            yield from csv.DictReader(TextIOWrapper(response, encoding="utf-8-sig", newline=""))


def walk(node):
    yield node
    children = node.get("children", {}).get("annotation_node", [])
    for child in children if isinstance(children, list) else [children]:
        yield from walk(child)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fitness-dir", type=Path, help="Directory containing the two published CSV files")
    parser.add_argument("--tree-dir", type=Path, help="Directory containing FAMILY.json PANTHER treeinfo responses")
    args = parser.parse_args()
    matrix = {r["locusId"]: r for r in rows("rb_tn_Seq_332.csv", args.fitness_dir) if r["locusId"] in GENES}
    print("Experiment", "Nitrogen source", *GENES, sep="\t")
    for sample in rows("updated_sample_table.csv", args.fitness_dir):
        if (sample["expGroup"] == "nitrogen source" and sample["condition_1"] in CONDITIONS
                and not sample["condition_2"]):
            exp = sample["expName"]
            print(exp, sample["condition_1"], *(f"{float(matrix[g][exp]):.2f}" for g in GENES), sep="\t")
    for family, node_id in NODES.items():
        if args.tree_dir:
            data = json.loads((args.tree_dir / f"{family}.json").read_text())
        else:
            url = f"https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family={family}"
            with urlopen(url, timeout=60) as response:
                data = json.load(response)
        report = data["search"]
        leaf = next(n for n in walk(report["tree_topology"]["annotation_node"]) if n["persistent_id"] == node_id)
        print(family, report["product"]["version"], node_id, leaf["tree_node_type"], leaf["node_name"], leaf["prop_sf_id"], sep="\t")
        for aspect in ("MF", "BP", "CC"):
            print(leaf[f"PANTHER_GO_SLIM_{aspect}"])


if __name__ == "__main__":
    main()
