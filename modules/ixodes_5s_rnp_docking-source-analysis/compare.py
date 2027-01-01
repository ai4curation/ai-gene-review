"""Compare the two current tick proteins with PANTHER 19 leaves from tick, human and yeast."""

import csv
import io
import sys

import requests
from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


# Each family has a single IXOSC leaf. The reference proteins are named in the studies.
TARGETS = {
    "PTHR12728": ("A0ACM8DL99", "Q9H7B2", "P36160"),
    "PTHR17602": ("A0ACM8E3R0", "Q15050", "Q08746"),
}


def uniprot_search(query, fields):
    response = requests.get(
        "https://rest.uniprot.org/uniprotkb/search",
        params={"query": query, "format": "tsv", "fields": fields},
        timeout=30,
    )
    response.raise_for_status()
    if response.headers["X-UniProt-Release"] != "2026_04":
        raise ValueError("The identifier table uses UniProt 2026_04")
    rows = list(csv.DictReader(io.StringIO(response.text), delimiter="\t"))
    if len(rows) != int(response.headers["X-Total-Results"]):
        raise ValueError(f"Incomplete UniProtKB results for {query}")
    return rows


def main():
    for family, (target, _, _) in TARGETS.items():
        hits = uniprot_search(f"organism_id:6945 AND xref:panther-{family}", "accession")
        accessions = [row["Entry"] for row in hits]
        if accessions != [target]:
            raise ValueError(f"Expected {target} as the sole tick hit for {family}, found {accessions}")

    query = " OR ".join(f"accession:{acc}" for group in TARGETS.values() for acc in group)
    rows = uniprot_search(query, "accession,gene_primary,organism_id,protein_name,xref_interpro,xref_panther,sequence")
    records = {row["Entry"]: row for row in rows}
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    release = PantherRelease()
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("tick_accession", "tick_gene", "tick_protein_name", "taxon", "family", "tick_InterPro", "tick_length",
                     "reference_gene", "PANTHER19_leaf", "leaf_PTN", "reference_length",
                     "identities", "paired", "tick_leaf_reference_MRCA", "event", "taxon_at_MRCA"))
    for family, (target, human, yeast) in TARGETS.items():
        tree = release.tree(family)
        if tree is None:
            raise ValueError(f"No tree for {family}")
        sequences = release.sequences(family)
        tick_leaf, = [node for node in tree.nodes.values() if node.long_id.startswith("IXOSC|")]
        row = records[target]
        if row["Organism (ID)"] != "6945" or family not in row["PANTHER"].split(";"):
            raise ValueError(f"Source identity mismatch for {target}")
        tick_sequence = row["Sequence"]
        for accession in (None, human, yeast):
            if accession is None:
                node, name = tick_leaf, tick_leaf.long_id.split("|")[1].split("=")[1]
            else:
                key = tree.find_leaf(f"UniProtKB:{accession}")
                if key is None:
                    raise ValueError(f"Missing {accession} in {family}")
                node, name = tree.nodes[key], records[accession]["Gene Names (primary)"]
            reference = sequences[node.long_id]
            counts = aligner.align(tick_sequence, reference)[0].counts()
            ancestor = tree.mrca(tick_leaf.an, node.an)
            writer.writerow((target, row["Gene Names (primary)"], row["Protein names"], row["Organism (ID)"], family,
                             row["InterPro"].strip(";"), len(tick_sequence), name, node.long_id,
                             tree.ptn_of[node.an], len(reference), counts.identities,
                             counts.identities + counts.mismatches, tree.ptn_of[ancestor],
                             tree.nodes[ancestor].event, tree.nodes[ancestor].taxon or "-"))


if __name__ == "__main__":
    main()
