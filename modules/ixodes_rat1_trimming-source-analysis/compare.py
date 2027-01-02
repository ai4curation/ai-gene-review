"""Place the current tick XRN proteins relative to the experimental comparators."""

import csv
import io
import sys

import requests
from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    family = "PTHR12341"
    response = requests.get(
        "https://rest.uniprot.org/uniprotkb/search",
        params={"query": f"organism_id:6945 AND xref:panther-{family}", "format": "tsv",
                "fields": "accession,gene_primary,protein_name,sequence", "size": 500},
        timeout=60,
    )
    response.raise_for_status()
    records = list(csv.DictReader(io.StringIO(response.text), delimiter="\t"))
    if response.headers["X-UniProt-Release"] != "2026_04":
        raise ValueError("Expected UniProtKB 2026_04")
    if not records or len(records) != int(response.headers["X-Total-Results"]):
        raise ValueError("Incomplete tick family search")

    release = PantherRelease()
    tree = release.tree(family)
    if tree is None:
        raise ValueError(f"Missing PANTHER 19 tree for {family}")
    sequences = release.sequences(family)
    tick_leaves = [n for n in tree.nodes.values() if n.long_id.startswith("IXOSC|")]
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("accession", "gene", "protein_name", "length", "archived_tick_leaf", "leaf_length",
                     "identities", "paired", "tick_PTN", "reference", "reference_leaf", "MRCA", "event", "taxon"))
    for row in sorted(records, key=lambda r: r["Entry"]):
        query = row["Sequence"]
        scores = {n.an: aligner.score(query, sequences[n.long_id]) for n in tick_leaves}
        best, = [n for n in tick_leaves if scores[n.an] == max(scores.values())]
        subject = sequences[best.long_id]
        counts = aligner.align(query, subject)[0].counts()
        for ref, name, species in (("Q02792", "Rat1", "YEAST"), ("Q9DBR1", "Xrn2", "MOUSE"),
                                   ("P22147", "Xrn1", "YEAST")):
            key = tree.find_leaf(f"UniProtKB:{ref}")
            if key is None or not tree.nodes[key].long_id.startswith(species + "|"):
                raise ValueError(f"Cannot identify {species} {ref}")
            ancestor = tree.mrca(best.an, key)
            if ancestor is None:
                raise ValueError(f"Missing common ancestor with {ref}")
            node = tree.nodes[ancestor]
            writer.writerow((row["Entry"], row["Gene Names (primary)"], row["Protein names"], len(query),
                             best.long_id, len(subject), counts.identities, counts.identities + counts.mismatches,
                             tree.ptn_of[best.an], name, tree.nodes[key].long_id, tree.ptn_of[ancestor],
                             node.event, node.taxon or "-"))


if __name__ == "__main__":
    main()
