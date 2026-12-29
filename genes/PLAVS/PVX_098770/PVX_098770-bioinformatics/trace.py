"""Report the imported TreeGrafter placement and its PAINT path using local release data."""
import argparse
import csv
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("release_db", type=Path)
args = parser.parse_args()
folder = Path(__file__).resolve().parents[1]
repo = folder.parents[2]
with (folder / f"{folder.name}-goa.tsv").open() as handle:
    rows = list(csv.DictReader(handle, delimiter="\t"))
accession, = {r["GENE PRODUCT ID"] for r in rows}
placement, = {p for r in rows for p in r["WITH/FROM"].split("|") if p.startswith("PANTHER:PTN")}
release = PantherRelease(args.release_db)
family, leaf = release.locate_node(placement)
tree = release.tree(family)
path = [tree.ptn_of[node] for node in tree.lineage(leaf)]
terms = {r["GO TERM"] for r in rows}
print("# TreeGrafter placement and family PAINT events\n")
print(f"PANTHER release {release.manifest()['release']}.")
print(f"{accession} has {len(release.locate_accession(accession))} indexed reference leaves.")
print(f"{placement} is the {tree.subfamily_of[leaf]} leaf {tree.nodes[leaf].long_id}.")
print(f"Root-to-leaf path: {', '.join(path)}.\n")
print("| Term | Node | Evidence | Negated | On path |")
print("| --- | --- | --- | --- | --- |")
with (repo / "interpro" / "panther" / family / f"{family}-paint.tsv").open() as handle:
    for event in csv.DictReader(handle, delimiter="\t"):
        if event["go_id"] in terms or (event["aspect"] == "P" and event["node"] in path):
            on_path = "yes" if event["node"] in path else "no"
            print(f"| {event['go_id']} | {event['node']} | {event['evidence']} | {event['negated']} | {on_path} |")
            for seed in event["seeds"].split("|"):
                if event["evidence"] == "IRD" and seed.startswith("PANTHER:PTN"):
                    ancestor = seed.removeprefix("PANTHER:")
                    inherited = "on" if ancestor in path else "off"
                    print(f"| {event['go_id']} | {ancestor} | ancestor referenced by IRD at {event['node']} | false | {inherited} path |")
