"""Compare tick family members with PANTHER 19 reference sequences from the assays."""

import csv
import sys

import requests
from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


# Human and yeast comparators, plus the yeast Rei1 paralog and the older tick leaf.
FAMILIES = {
    "PTHR10804": ["Q9UQ80", "Q03862"],
    "PTHR44029": ["Q5F1R6", "P53863"],
    "PTHR13182": ["Q969S3", "P38344", "Q06709", "B7QL67"],
}


def placement(accession):
    """Read the stable PANTHER node, if exported with this product's annotations."""
    response = requests.get(
        "https://www.ebi.ac.uk/QuickGO/services/annotation/search",
        params={"geneProductId": f"UniProtKB:{accession}", "limit": 100},
        headers={"Accept": "application/json"}, timeout=60,
    )
    response.raise_for_status()
    data = response.json()
    if data["numberOfHits"] != len(data["results"]):
        raise ValueError(f"Incomplete QuickGO results for {accession}")
    nodes = {
        ref["id"] for row in data["results"] for group in row.get("withFrom") or []
        for ref in group["connectedXrefs"]
        if ref["db"] == "PANTHER" and ref["id"].startswith("PTN")
    }
    if len(nodes) > 1:
        raise ValueError(f"Ambiguous placements for {accession}: {sorted(nodes)}")
    return next(iter(nodes), None)


def main():
    families = " OR ".join(f"xref:panther-{family}" for family in FAMILIES)
    response = requests.get(
        "https://rest.uniprot.org/uniprotkb/search",
        params={"query": f"organism_id:6945 AND ({families})", "format": "tsv", "size": 500,
                "fields": "accession,gene_names,protein_name,xref_panther,xref_interpro,sequence"},
        timeout=60,
    )
    response.raise_for_status()
    records = list(csv.reader(response.text.splitlines(), delimiter="\t"))[1:]
    if len(records) != int(response.headers["x-total-results"]):
        raise ValueError("Incomplete UniProt family search")
    release = PantherRelease()
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(["tick", "gene", "record_name", "family", "InterPro", "tick_node", "node_taxon_or_member",
                  "reference", "reference_node", "identical", "paired", "tick_length", "reference_length",
                  "shared_node", "event", "duplications_to_reference"])
    for accession, gene, name, panther, interpro, sequence in sorted(records):
        family, = set(panther.split(";")) & FAMILIES.keys()
        tree = release.tree(family)
        if tree is None:
            raise ValueError(f"Missing release tree for {family}")
        sequences = release.sequences(family)
        ptn = placement(accession)
        node = tree.nodes[tree.an_of[ptn]] if ptn else None
        for comparator in FAMILIES[family]:
            leaf = tree.find_leaf(f"UniProtKB:{comparator}")
            if leaf is None:
                raise ValueError(f"Missing reference leaf for {comparator}")
            reference = sequences[tree.nodes[leaf].long_id]
            alignment = aligner.align(sequence, reference)[0]
            counts = alignment.counts()
            ancestor = tree.mrca(node.an, leaf) if node else None
            duplications = [
                tree.ptn_of[n] for n in tree.path(ancestor, leaf)
                if tree.nodes[n].event == "DUPLICATION"
            ] if ancestor else []
            out.writerow([accession, gene, name, family, interpro, ptn or "-",
                          (node.long_id or node.taxon) if node else "-", comparator, tree.ptn_of[leaf],
                          counts.identities, counts.identities + counts.mismatches, len(sequence),
                          len(reference), tree.ptn_of[ancestor] if ancestor else "-",
                          tree.nodes[ancestor].event if ancestor else "-", ",".join(duplications) or "-"])


if __name__ == "__main__":
    main()
