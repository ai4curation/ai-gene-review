"""Identify tick symportin and its candidate cargoes using named human and yeast references."""

import csv
import io
import sys

import requests
from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


# UniProtKB family search in the tick, with characterized references for each role.
REFERENCES = {
    "PTHR13347": ("Q7Z4Q2", "Q07395"),
    "PTHR23410": ("P46777",),
    "PTHR11994": ("P62913",),
}


def main():
    families = " OR ".join("xref:panther-" + family for family in REFERENCES)
    queries = [f"(organism_id:6945 AND ({families}))"]
    queries.extend("accession:" + accession for refs in REFERENCES.values() for accession in refs)
    response = requests.get(
        "https://rest.uniprot.org/uniprotkb/search",
        params={"query": " OR ".join(queries), "format": "tsv", "size": 500,
                "fields": "accession,organism_id,gene_primary,protein_name,length,xref_interpro,xref_panther,sequence"},
        timeout=45,
    )
    response.raise_for_status()
    if response.headers["X-UniProt-Release"] != "2026_04" or "next" in response.links:
        raise ValueError("Expected complete results for UniProtKB release 2026_04")
    records = {row["Entry"]: row for row in csv.DictReader(io.StringIO(response.text), delimiter="\t")}
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    release = PantherRelease()
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("tick_accession", "tick_gene", "protein_name", "tick_taxon", "tick_length", "family",
                     "tick_InterPro", "reference_gene", "PANTHER19_reference_leaf", "reference_PTN",
                     "reference_length", "identities", "aligned_pairs"))
    for family, refs in REFERENCES.items():
        tree = release.tree(family)
        if tree is None:
            raise ValueError(f"Missing PANTHER 19 tree for {family}")
        for target in sorted(records):
            row = records[target]
            if row["Organism (ID)"] != "6945" or family not in row["PANTHER"].split(";"):
                continue
            for ref in refs:
                node = tree.find_leaf("UniProtKB:" + ref)
                if node is None:
                    raise ValueError(f"Missing reference leaf {ref} in {family}")
                donor = records[ref]
                counts = aligner.align(row["Sequence"], donor["Sequence"])[0].counts()
                writer.writerow((target, row["Gene Names (primary)"] or "-", row["Protein names"],
                                 row["Organism (ID)"], row["Length"], family, row["InterPro"].strip(";"),
                                 donor["Gene Names (primary)"], tree.nodes[node].long_id, tree.ptn_of[node],
                                 donor["Length"], counts.identities, counts.identities + counts.mismatches))


if __name__ == "__main__":
    main()
