"""Inspect the family path of VX1's UniProt similarity source.

Run from the checkout root with the PANTHER 19 SQLite release as the argument.
"""
import argparse
import csv
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release_db", type=Path)
    args = parser.parse_args()
    target = Path("genes/PLAVS/VX1/VX1-uniprot.txt").read_text()
    donor = Path("genes/PLAF7/FP1/FP1-uniprot.txt").read_text()
    family, = [line.split(";")[1].strip() for line in target.splitlines()
               if line.startswith("DR   PANTHER;") and ":SF" not in line]
    release = PantherRelease(args.release_db)
    target_ac = next(line[5:].split(";")[0] for line in target.splitlines() if line.startswith("AC   "))
    accessions = next(line[5:].strip(";").split("; ") for line in donor.splitlines() if line.startswith("AC   "))
    tree = release.tree(family)
    matches = {an for ac in accessions for f, an in release.locate_accession(ac) if f == family}
    leaf, = matches
    lineage = [tree.ptn_of[an] for an in tree.lineage(leaf)]
    print(f"PANTHER {release.manifest()['release']}, {family}.")
    print(f"{target_ac}: {len(release.locate_accession(target_ac))} indexed reference leaves.")
    print(f"FP1 ({', '.join(accessions)}): {tree.nodes[leaf].long_id}, leaf {tree.ptn_of[leaf]}.")
    print("Reference path: " + ", ".join(lineage))
    table = Path("interpro/panther") / family / f"{family}-paint.tsv"
    with table.open() as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row["go_id"] == "GO:0004197" and (row["node"] in lineage or row["taxon"] == "taxon:36329"):
                scope = "on FP1 path" if row["node"] in lineage else "outside FP1 path"
                print(f"{row['node']} {row['go_id']} {row['evidence']} ({scope}).")


if __name__ == "__main__":
    main()
