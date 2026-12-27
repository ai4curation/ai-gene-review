"""Compare accession-based PANTHER 19 tree placements with the cached family entries."""
import csv
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    accessions = ("Q7PRH1", "Q7K4V4", "A1ZBR5", "Q9H8T0")
    placements = {}
    family_dir = Path("interpro/panther")
    for accession in accessions:
        matches = release.locate_accession(accession)
        if len(matches) != 1:
            raise ValueError(f"Expected one release 19 leaf for {accession}, found {matches}")
        family, leaf = matches[0]
        tree = release.tree(family)
        placements[accession] = (family, leaf)
        print(f"{accession} is leaf {tree.ptn_of[leaf]} in {tree.subfamily_of[leaf]}.")

    # These entry snapshots are indexed by family and may use a newer family number.
    for family in sorted({family for family, _ in placements.values()}):
        with (family_dir / family / f"{family}-entries.csv").open() as stream:
            members = {entry["id"] for entry in csv.DictReader(stream)}
        shared = ", ".join(acc for acc in accessions if acc in members)
        print(f"Cached {family} entries among the four accessions: {shared or 'none'}.")

    insect_family, mosquito = placements["Q7PRH1"]
    if any(placements[acc][0] != insect_family for acc in ("Q7K4V4", "A1ZBR5")):
        raise ValueError("The insect leaves must be in one release tree to trace their common ancestors.")
    tree = release.tree(insect_family)
    lineage = {tree.ptn_of.get(node) for node in tree.lineage(mosquito)}
    with (family_dir / insect_family / f"{insect_family}-paint.tsv").open() as stream:
        for gain in csv.DictReader(stream, delimiter="\t"):
            if gain["node"] in lineage:
                print(f'Q7PRH1 lineage: {gain["node"]} {gain["go_id"]} {gain["evidence"]} negated={gain["negated"]}.')
    fly_ancestor = tree.mrca(placements["Q7K4V4"][1], placements["A1ZBR5"][1])
    split = tree.mrca(mosquito, fly_ancestor)
    print(f"The mosquito and fly lineages split at {tree.nodes[split].event.lower()} node {tree.ptn_of[split]}.")
    print(f"The two fly genes split at {tree.nodes[fly_ancestor].event.lower()} node {tree.ptn_of[fly_ancestor]} below that speciation.")


if __name__ == "__main__":
    main()
