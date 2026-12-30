"""Report where the assayed proteins sit relative to the released PAINT gains."""
import csv
import sys
from pathlib import Path

import requests

from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease

FAMILY = "PTHR12271"
ASSAYED = ("Q9NVV4", "O46102", "F1NBW0", "Q6PIY7", "O17087", "O13833",
           "O64642", "Q9H6E5", "Q5TAX3", "Q5VYS8")


def main():
    tree = PantherRelease(DEFAULT_DB).tree(FAMILY)
    with Path(__file__).with_name(f"{FAMILY}-paint.tsv").open() as handle:
        paint_nodes = {row["node"] for row in csv.DictReader(handle, delimiter="\t")}

    response = requests.get(
        "https://rest.uniprot.org/uniprotkb/accessions",
        params={"accessions": ",".join(ASSAYED), "format": "json",
                "fields": "accession,gene_names,organism_name,xref_panther"},
        timeout=60,
    )
    response.raise_for_status()
    entries = {entry["primaryAccession"]: entry for entry in response.json()["results"]}
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["accession", "organism", "gene", "tree_leaf", "subfamily_19",
                     "current_UniProt_subfamily", "PAINT_nodes_root_to_leaf"])
    for accession in ASSAYED:
        leaf = tree.find_leaf(f"UniProtKB:{accession}")
        if leaf is None:
            raise ValueError(f"{accession} missing from {FAMILY} release tree")
        entry = entries[accession]
        panther = sorted({x["id"] for x in entry.get("uniProtKBCrossReferences", [])
                          if x["database"] == "PANTHER" and ":SF" in x["id"]})
        nodes = [tree.ptn_of[an] for an in tree.path(tree.root, leaf)
                 if tree.ptn_of.get(an) in paint_nodes]
        genes = entry.get("genes", [])
        gene = genes[0].get("geneName", {}).get("value", "") if genes else ""
        writer.writerow([accession, entry["organism"]["scientificName"], gene,
                         tree.ptn_of[leaf], tree.subfamily_of[leaf],
                         "|".join(panther), "|".join(nodes)])


if __name__ == "__main__":
    main()
