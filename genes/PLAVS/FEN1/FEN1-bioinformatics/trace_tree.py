"""Print the TreeGrafter placement and the PAINT records on its lineage."""
import argparse
import csv
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("release_db", type=Path)
args = parser.parse_args()
release = PantherRelease(args.release_db)
gene_dir = Path(__file__).resolve().parents[1]
repo = gene_dir.parents[2]
with (gene_dir / "FEN1-goa.tsv").open() as handle:
    annotations = list(csv.DictReader(handle, delimiter="\t"))
accession, = {row["GENE PRODUCT ID"] for row in annotations}
placements = {}
for row in annotations:
    for source in row["WITH/FROM"].split("|"):
        if source.startswith("PANTHER:PTN"):
            placements.setdefault(source, set()).add(row["GO TERM"])

print("# FEN1 TreeGrafter and PAINT")
print()
print(f"PANTHER release {release.manifest()['release']}.")
print(f"Reference leaves for {accession}: {len(release.locate_accession(accession))}.")
for source, terms in sorted(placements.items()):
    family, an = release.locate_node(source)
    tree = release.tree(family)
    print(f"The TreeGrafter node {source} is {tree.nodes[an].event} {an} "
          f"in {tree.subfamily_of[an]} with identifier {tree.nodes[an].long_id}.")
    path = [tree.ptn_of[node] for node in tree.lineage(an)]
    print(f"Root-to-placement path: {', '.join(path)}.")
    paint_file = repo / "interpro" / "panther" / family / f"{family}-paint.tsv"
    print()
    print("| Term | PAINT node | Evidence | On placement path |")
    print("| --- | --- | --- | --- |")
    with paint_file.open() as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row["go_id"] in terms:
                on_path = "yes" if row["node"] in path else "no"
                print(f"| {row['go_id']} | {row['node']} | {row['evidence']} | {on_path} |")
