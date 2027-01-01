"""Trace the target's TreeGrafter placement against matching-release PAINT gains and losses."""
import argparse
import csv
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("release_db", type=Path)
parser.add_argument("ibd_gaf", type=Path)
args = parser.parse_args()
release = PantherRelease(args.release_db)
gene = Path(__file__).resolve().parents[1]
with (gene / f"{gene.name}-goa.tsv").open() as handle:
    goa = list(csv.DictReader(handle, delimiter="\t"))
accession, = {row["GENE PRODUCT ID"] for row in goa}
placement, = {entity for row in goa for entity in row["WITH/FROM"].split("|")
              if entity.startswith("PANTHER:PTN")}
family, leaf = release.locate_node(placement)
tree = release.tree(family)
path = [tree.ptn_of[node] for node in tree.lineage(leaf)]
print("# U1-70K TreeGrafter placement and PAINT scope")
print()
print(f"PANTHER release {release.manifest()['release']}.")
print(f"{accession} has {len(release.locate_accession(accession))} indexed reference leaves.")
print(f"{placement} is the {tree.subfamily_of[leaf]} leaf {tree.nodes[leaf].long_id}.")
print(f"Path from the root to the placement: {', '.join(path)}.")
print()
print("| Term | Node | Evidence | On path | WITH/FROM |")
print("| --- | --- | --- | --- | --- |")
terms = {row["GO TERM"] for row in goa}
placed_terms = {row["GO TERM"] for row in goa if placement in row["WITH/FROM"].split("|")}
on_path_gains = set()
with args.ibd_gaf.open() as handle:
    for row in csv.reader((line for line in handle if not line.startswith("!")), delimiter="\t"):
        if row and row[1] in tree.an_of and row[4] in terms and row[6] in {"IBD", "IRD", "IKR"}:
            on_path = "yes" if row[1] in path else "no"
            if on_path == "yes" and row[6] == "IBD" and "NOT" not in row[3].split("|"):
                on_path_gains.add(row[4])
            donors = row[7].replace("|", ", ")
            print(f"| {row[4]} | {row[1]} | {row[6]} | {on_path} | {donors} |")

for term in sorted(placed_terms - on_path_gains):
    print(f"\nNo exact on-path IBD for {term} in the supplied PAINT GAF.")
