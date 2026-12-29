"""Compare the PANTHER 19 PAINT node map with versioned responses from the public tree service."""
import argparse
import csv
import gzip
from pathlib import Path
import requests
from ai_gene_review.etl.panther_trees import compact_tree

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("treegrafter", type=Path, help="PAINT_TreeGrafter_Annotations_TOTAL.txt.gz from the pinned snapshot")
args = parser.parse_args()
folder = Path(__file__).resolve().parents[1]
with (folder / "PTHR46093-paint.tsv").open() as stream:
    nodes = {row["node"] for row in csv.DictReader(stream, delimiter="\t")}
nodes.update(["PTN004621182", "PTN002577119"])
source_rows = {}
with gzip.open(args.treegrafter, "rt") as stream:
    for line in stream:
        fields = line.strip().split()
        for field in fields:
            if field in nodes:
                source_rows.setdefault(field, set()).add(fields[0])
families = ["PTHR46093", "PTHR23113", "PTHR23244", "PTHR24033"]
trees = {}
for family in families:
    response = requests.get("https://www.pantherdb.org/services/oai/pantherdb/treeinfo",
                            params={"family": family}, timeout=60)
    response.raise_for_status()
    data = response.json()
    if str(data["search"]["product"]["version"]) not in {"20", "20.0"}:
        raise ValueError("This comparison requires a release-20 tree response")
    trees[family] = compact_tree(data)
print("PTN", "PAINT TreeGrafter family:AN", "release-20 returned family",
      "release-20 descendants", "Q7Z7M0 below", "P39717 and Q08886 below", sep="\t")
for node in sorted(nodes):
    hits = [(f, tree["under"][node]) for f,tree in trees.items() if node in tree["under"]]
    accessions = {trees[f]["leaves"][leaf].get("uniprot") for f, leaves in hits for leaf in leaves}
    print(node, "|".join(sorted(source_rows.get(node, []))) or "not listed",
          "|".join(f for f,_ in hits) or "not found in the four trees",
          "|".join(str(len(leaves)) for _,leaves in hits) or "unavailable",
          ("yes" if "Q7Z7M0" in accessions else "no") if hits else "unavailable",
          ("yes" if {"P39717","Q08886"} <= accessions else "no") if hits else "unavailable", sep="\t")
