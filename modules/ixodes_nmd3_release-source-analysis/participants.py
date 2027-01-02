"""Tabulate tick Nmd3, Lsg1 and uL16 family members and experimental comparators.

Run from the repository root with the project runtime and PANTHER release 19:
    uv run python modules/ixodes_nmd3_release-source-analysis/participants.py
"""

import csv
import sys

import requests

from ai_gene_review.etl.panther_release import PantherRelease


# Graft assignments from the QuickGO WITH/FROM column, retrieved 2027-01-01.
# For uL16, sequence identity links the current record to the release-19 leaf.
COMPARATORS = {
    "PTHR12746": "P38861",
    "PTHR45709": "P53145",
    "PTHR11726": "P41805",
}
GRAFTS = {
    "A0ACM8DL15": "PTN000978452",
    "A0ACM8DXR8": "PTN000872536",
    "A0ACM8EBE3": "PTN000872589",
}


def main():
    tick_families = " OR ".join(f"xref:panther-{family}" for family in COMPARATORS)
    accessions = [*COMPARATORS.values(), "Q9H089"]
    donors = " OR ".join(f"accession:{accession}" for accession in accessions)
    query = f"(organism_id:6945 AND ({tick_families})) OR {donors}"
    fields = "accession,organism_id,gene_names,protein_name,xref_panther,sequence"
    response = requests.get("https://rest.uniprot.org/uniprotkb/search", timeout=60,
                            params={"query": query, "fields": fields, "format": "json", "size": 500})
    response.raise_for_status()
    records = {r["primaryAccession"]: r for r in response.json()["results"]}
    if len(records) != int(response.headers["x-total-results"]):
        raise SystemExit("Incomplete UniProt result set")
    if records["A0ACM8DGE5"]["sequence"]["value"] != records["Q4PMB5"]["sequence"]["value"]:
        raise SystemExit("Recheck the sequence link to the tick uL16 tree leaf")

    release = PantherRelease()
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(["accession", "taxon", "gene", "protein_name", "length", "crc64", "family",
                  "reference_node", "yeast_comparator", "shared_node", "event"])
    for accession, record in sorted(records.items()):
        family = next(r["id"] for r in record["uniProtKBCrossReferences"] if r["id"] in COMPARATORS)
        tree = release.tree(family)
        if tree is None:
            raise SystemExit(f"Missing tree for {family}")
        if accession in GRAFTS:
            node = tree.an_of[GRAFTS[accession]]
        else:
            leaf_accession = "Q4PMB5" if accession == "A0ACM8DGE5" else accession
            node = tree.find_leaf(f"UniProtKB:{leaf_accession}")
        comparator = COMPARATORS[family]
        yeast = tree.find_leaf(f"UniProtKB:{comparator}")
        if node is None or yeast is None:
            raise SystemExit(f"Missing reference placement for {accession} or {comparator}")
        ancestor = tree.mrca(node, yeast)
        name = record["proteinDescription"]["recommendedName"]["fullName"]["value"]
        gene = next((g["geneName"]["value"] for g in record.get("genes", []) if "geneName" in g), "")
        seq = record["sequence"]
        out.writerow([accession, record["organism"]["taxonId"], gene, name, seq["length"],
                      seq["crc64"], family, tree.ptn_of[node], comparator, tree.ptn_of[ancestor],
                      tree.nodes[ancestor].event])


if __name__ == "__main__":
    main()
