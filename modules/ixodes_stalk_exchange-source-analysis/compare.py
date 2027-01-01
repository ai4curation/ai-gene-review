"""Report all tick members of the three stalk-exchange families and their placements."""

import csv
import sys

import requests

from ai_gene_review.etl.panther_release import PantherRelease


# Experimental budding-yeast comparators and the human comparator for the HeLa assay.
COMPARATORS = {
    "PTHR45841": ("P33201", "Q9UKD2"),
    "PTHR45848": ("Q02256", "Q9UNI6"),
    "PTHR45699": ("P05317", "P05388"),
}


def placement(accession):
    response = requests.get(
        "https://www.ebi.ac.uk/QuickGO/services/annotation/search",
        params={"geneProductId": f"UniProtKB:{accession}", "limit": 100},
        headers={"Accept": "application/json"},
        timeout=60,
    )
    response.raise_for_status()
    data = response.json()
    if data["numberOfHits"] != len(data["results"]):
        raise ValueError(f"Incomplete annotation list for {accession}")
    nodes = {
        ref["id"]
        for row in data["results"]
        for group in row.get("withFrom") or []
        for ref in group["connectedXrefs"]
        if ref["db"] == "PANTHER" and ref["id"].startswith("PTN")
    }
    if len(nodes) != 1:
        raise ValueError(f"Expected one PANTHER placement for {accession}, found {nodes}")
    return nodes.pop()


def main():
    families = " OR ".join(f"xref:panther-{family}" for family in COMPARATORS)
    response = requests.get(
        "https://rest.uniprot.org/uniprotkb/search",
        params={"query": f"organism_id:6945 AND ({families})", "format": "tsv", "size": 500,
                "fields": "accession,gene_names,protein_name,length,xref_geneid,xref_panther,xref_interpro"},
        timeout=60,
    )
    response.raise_for_status()
    records = list(csv.reader(response.text.splitlines(), delimiter="\t"))[1:]
    if len(records) != int(response.headers["x-total-results"]):
        raise ValueError("Incomplete UniProt family search")
    release = PantherRelease()
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(["accession", "gene", "protein", "length", "GeneID", "PANTHER", "InterPro",
                  "placement", "placement_taxon_or_reference", "yeast", "yeast_MRCA", "yeast_event",
                  "human", "human_MRCA", "human_event"])
    for row in sorted(records):
        accession = row[0]
        family, = set(row[5].split(";")) & COMPARATORS.keys()
        tree = release.tree(family)
        if tree is None:
            raise ValueError(f"Missing release tree for {family}")
        node = placement(accession)
        tick = tree.an_of[node]
        comparison = []
        for donor in COMPARATORS[family]:
            leaf = tree.find_leaf(f"UniProtKB:{donor}")
            if leaf is None:
                raise ValueError(f"Missing comparator {donor} in {family}")
            ancestor = tree.mrca(tick, leaf)
            comparison.extend([donor, tree.ptn_of[ancestor], tree.nodes[ancestor].event])
        out.writerow([*row, node, tree.nodes[tick].long_id or tree.nodes[tick].taxon, *comparison])


if __name__ == "__main__":
    main()
