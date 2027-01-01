"""Reproduce the MT-CYB placement with the repository's PANTHER release database."""
import argparse
import csv
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release_db", type=Path)
    args = parser.parse_args()
    gene = Path(__file__).resolve().parents[1]
    with (gene / f"{gene.name}-goa.tsv").open() as handle:
        annotations = list(csv.DictReader(handle, delimiter="\t"))
    accession, = {row["GENE PRODUCT ID"] for row in annotations}
    node, = {entity for row in annotations for entity in row["WITH/FROM"].split("|")
             if entity.startswith("PANTHER:PTN")}
    release = PantherRelease(args.release_db)
    family, leaf = release.locate_node(node)
    tree = release.tree(family)
    lineage = [tree.ptn_of[an] for an in tree.lineage(leaf)]
    print(f"# {gene.name} TreeGrafter placement")
    print(f"\nPANTHER release {release.manifest()['release']}.")
    print(f"{accession} has {len(release.locate_accession(accession))} indexed reference leaves.")
    print(f"{node} maps to {tree.nodes[leaf].long_id} in {tree.subfamily_of[leaf]}.")
    print(f"Path from root to reference leaf: {', '.join(lineage)}.")
    print("\nPAINT rows on this path in the tracked family table:")
    paint = gene.parents[2] / "interpro/panther" / family / f"{family}-paint.tsv"
    with paint.open() as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row["node"] in lineage:
                print(f"- {row['node']} {row['go_id']} {row['evidence']} (negated={row['negated']}).")


if __name__ == "__main__":
    main()
