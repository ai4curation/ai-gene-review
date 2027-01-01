"""Compare indexed tick family members to yeast Spb1/Nog2 and their archived tick relatives."""

import csv
import io
import sys

import requests
from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


YEAST = {"PTHR10920": "P25582", "PTHR11089": "P53742"}


def main():
    families = " OR ".join(f"xref:panther-{family}" for family in YEAST)
    donors = " OR ".join(f"accession:{acc}" for acc in YEAST.values())
    response = requests.get(
        "https://rest.uniprot.org/uniprotkb/search",
        params={
            "query": f"(organism_id:6945 AND ({families})) OR {donors}",
            "format": "tsv",
            "size": 500,
            "fields": "accession,organism_id,gene_primary,protein_name,xref_panther,sequence",
        },
        timeout=45,
    )
    response.raise_for_status()
    rows = list(csv.DictReader(io.StringIO(response.text), delimiter="\t"))
    if response.headers["X-UniProt-Release"] != "2026_04" or len(rows) != int(response.headers["X-Total-Results"]):
        raise ValueError("Expected the complete UniProtKB 2026_04 search results")
    records = {r["Entry"]: r for r in rows}
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    release = PantherRelease()
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(("taxon", "tick_accession", "tick_gene", "tick_protein", "current_family", "tick_length",
                  "archived_tick_leaf", "tick_leaf_PTN", "identities_to_leaf", "paired_to_leaf",
                  "yeast_leaf", "yeast_leaf_PTN", "identities_to_yeast", "paired_to_yeast",
                  "archived_tick_yeast_MRCA", "event", "ancestor_taxon"))
    for family, donor in YEAST.items():
        tree = release.tree(family)
        if tree is None:
            raise ValueError(f"Missing PANTHER 19 tree {family}")
        key = tree.find_leaf(f"UniProtKB:{donor}")
        if key is None or records[donor]["Organism (ID)"] != "559292":
            raise ValueError(f"Cannot identify yeast reference {donor}")
        yeast = tree.nodes[key]
        sequences = release.sequences(family)
        leaves = [node for node in tree.nodes.values() if node.long_id.startswith("IXOSC|")]
        for accession, row in sorted(records.items()):
            if row["Organism (ID)"] != "6945" or family not in row["PANTHER"].split(";"):
                continue
            seq = row["Sequence"]
            scores = {n.an: aligner.score(seq, sequences[n.long_id]) for n in leaves}
            best, = [n for n in leaves if scores[n.an] == max(scores.values())]
            local = aligner.align(seq, sequences[best.long_id])[0].counts()
            ref = aligner.align(seq, sequences[yeast.long_id])[0].counts()
            ancestor = tree.mrca(best.an, key)
            out.writerow(("6945", accession, row["Gene Names (primary)"], row["Protein names"],
                          row["PANTHER"].strip(";"), len(seq), best.long_id, tree.ptn_of[best.an],
                          local.identities, local.identities + local.mismatches, yeast.long_id, tree.ptn_of[key],
                          ref.identities, ref.identities + ref.mismatches, tree.ptn_of[ancestor],
                          tree.nodes[ancestor].event, tree.nodes[ancestor].taxon or "-"))


if __name__ == "__main__":
    main()
