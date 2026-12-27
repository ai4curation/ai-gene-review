"""Trace the FTS leaves and term gains against the repository's PANTHER release 19."""
import csv
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    fly_leaves = []
    for family, accessions in [
        ("PTHR24067", ["Q7PRH1", "Q7K4V4", "A1ZBR5"]),
        ("PTHR24068", ["Q9H8T0"]),
    ]:
        tree = release.tree(family)
        paint = Path("interpro/panther") / family / f"{family}-paint.tsv"
        with paint.open() as stream:
            gains = list(csv.DictReader(stream, delimiter="\t"))
        for accession in accessions:
            leaf = tree.find_leaf("UniProtKB:" + accession)
            assert leaf is not None, accession
            print(f"{accession} is leaf {tree.ptn_of[leaf]} in {tree.subfamily_of[leaf]}.")
            if family == "PTHR24067":
                fly_leaves.append(leaf)
            if accession == "Q7PRH1":
                path = {tree.ptn_of.get(n) for n in tree.lineage(leaf)}
                for row in gains:
                    if row["node"] in path:
                        print(f'{accession} lineage: {row["node"]} {row["go_id"]} {row["evidence"]} negated={row["negated"]}.')
        if family == "PTHR24067":
            mosquito, peo, paralog = fly_leaves
            fly_ancestor = tree.mrca(peo, paralog)
            split = tree.mrca(mosquito, fly_ancestor)
            print(f"The mosquito and fly lineages split at {tree.nodes[split].event.lower()} node {tree.ptn_of[split]}.")
            print(f"The two fly genes split at {tree.nodes[fly_ancestor].event.lower()} node {tree.ptn_of[fly_ancestor]} below that speciation.")


if __name__ == "__main__":
    main()
