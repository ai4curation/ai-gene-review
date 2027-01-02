"""Compare UniProt 2026_04 tick family members and their annotation sources in PANTHER 19.0."""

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


def annotation_source(accession):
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
    nodes = set()
    provenance = set()
    for row in data["results"]:
        if row["geneProductId"] != f"UniProtKB:{accession}":
            continue
        row_nodes = {
            ref["id"]
            for group in row.get("withFrom") or []
            for ref in group["connectedXrefs"]
            if ref["db"] == "PANTHER" and ref["id"].startswith("PTN")
        }
        if row_nodes:
            nodes.update(row_nodes)
            provenance.add(f"{row['goEvidence']}|{row['assignedBy']}|{row['reference']}")
    if len(nodes) != 1:
        raise ValueError(f"Expected one annotation source node for {accession}, found {sorted(nodes)}")
    return nodes.pop(), ";".join(sorted(provenance))


def main():
    families = " OR ".join(f"xref:panther-{family}" for family in COMPARATORS)
    response = requests.get(
        "https://rest.uniprot.org/uniprotkb/search",
        params={"query": f"organism_id:6945 AND ({families})", "format": "tsv", "size": 500,
                "fields": "accession,gene_names,protein_name,length,xref_geneid,xref_panther,xref_interpro,sequence"},
        timeout=60,
    )
    response.raise_for_status()
    uniprot_version = response.headers.get("x-uniprot-release")
    if uniprot_version != "2026_04":
        raise ValueError(f"Expected UniProt release 2026_04, found {uniprot_version}")
    records = list(csv.reader(response.text.splitlines(), delimiter="\t"))[1:]
    if len(records) != int(response.headers["x-total-results"]):
        raise ValueError("Incomplete UniProt family search")
    release = PantherRelease()
    panther_version = release.manifest()["release"]
    if panther_version != "19.0":
        raise ValueError(f"Expected PANTHER release 19.0, found {panther_version}")
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(["accession", "gene", "protein", "length", "GeneID", "PANTHER", "InterPro",
                  "accession_leaf", "annotation_source_node", "source_taxon_or_reference",
                  "source_leaf_sequence_identical", "annotation_provenance",
                  "yeast", "source_yeast_MRCA", "source_yeast_event",
                  "human", "source_human_MRCA", "source_human_event"])
    for row in sorted(records):
        accession = row[0]
        family, = set(row[5].split(";")) & COMPARATORS.keys()
        tree = release.tree(family)
        if tree is None:
            raise ValueError(f"Missing release tree for {family}")
        accession_leaf = tree.find_leaf(f"UniProtKB:{accession}")
        if accession_leaf is not None:
            raise ValueError(f"Found an exact leaf for {accession} in {family}: {accession_leaf}; revisit comparison")
        source_id, provenance = annotation_source(accession)
        source = tree.an_of[source_id]
        source_record = tree.nodes[source]
        sequence_match = "-"
        if source_record.long_id:
            reference_sequence = release.sequences(family)[source_record.long_id]
            sequence_match = str(reference_sequence == row[-1])
        comparison = []
        for donor in COMPARATORS[family]:
            leaf = tree.find_leaf(f"UniProtKB:{donor}")
            if leaf is None:
                raise ValueError(f"Missing comparator {donor} in {family}")
            ancestor = tree.mrca(source, leaf)
            comparison.extend([donor, tree.ptn_of[ancestor], tree.nodes[ancestor].event])
        out.writerow([*row[:-1], "-", source_id, source_record.long_id or source_record.taxon,
                      sequence_match, provenance, *comparison])


if __name__ == "__main__":
    main()
