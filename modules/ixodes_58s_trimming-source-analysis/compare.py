"""Compare current I. scapularis exoribonucleases with archived PANTHER 19 leaves."""

import csv
import io
import sys

import requests
from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


REFERENCES = {
    "PTHR23355": {"Q08162": ("YEAST", "Rrp44/Dis3"), "Q9CSH3": ("MOUSE", "Dis3")},
    "PTHR12124": {"Q12149": ("YEAST", "Rrp6"), "P56960": ("MOUSE", "Exosc10")},
}


def main():
    families = " OR ".join(f"xref:panther-{family}" for family in REFERENCES)
    response = requests.get(
        "https://rest.uniprot.org/uniprotkb/search",
        params={"query": f"organism_id:6945 AND ({families})",
                "format": "tsv", "size": 500,
                "fields": "accession,gene_primary,protein_name,xref_panther,sequence"},
        timeout=60,
    )
    response.raise_for_status()
    records = sorted(csv.DictReader(io.StringIO(response.text), delimiter="\t"),
                     key=lambda row: row["Entry"])
    if response.headers["X-UniProt-Release"] != "2026_04" or len(records) != int(response.headers["X-Total-Results"]):
        raise ValueError("Expected the complete UniProtKB 2026_04 search results")

    release = PantherRelease()
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(("tick_accession", "gene", "protein_name", "panther", "length", "archived_tick_leaf",
                  "tick_PTN", "identities", "paired", "reference_gene", "reference_leaf", "reference_PTN",
                  "MRCA", "event", "ancestor_taxon"))
    for family, references in REFERENCES.items():
        tree = release.tree(family)
        if tree is None:
            raise ValueError(f"Missing tree for {family}")
        sequences = release.sequences(family)
        tick_leaves = [node for node in tree.nodes.values() if node.long_id.startswith("IXOSC|")]
        if not tick_leaves:
            raise ValueError(f"No archived tick sequences for {family}")
        for row in records:
            if family not in row["PANTHER"].split(";"):
                continue
            sequence = row["Sequence"]
            scores = {node.an: aligner.score(sequence, sequences[node.long_id]) for node in tick_leaves}
            best, = [node for node in tick_leaves if scores[node.an] == max(scores.values())]
            counts = aligner.align(sequence, sequences[best.long_id])[0].counts()
            for accession, (species, gene) in references.items():
                key = tree.find_leaf(f"UniProtKB:{accession}")
                if key is None or not tree.nodes[key].long_id.startswith(species + "|"):
                    raise ValueError(f"Missing {species} leaf {accession}")
                ancestor = tree.mrca(best.an, key)
                if ancestor is None:
                    raise ValueError(f"No shared ancestor with {accession}")
                out.writerow((row["Entry"], row["Gene Names (primary)"], row["Protein names"],
                              row["PANTHER"].strip(";"), len(sequence), best.long_id, tree.ptn_of[best.an],
                              counts.identities, counts.identities + counts.mismatches, gene,
                              tree.nodes[key].long_id, tree.ptn_of[key], tree.ptn_of[ancestor],
                              tree.nodes[ancestor].event, tree.nodes[ancestor].taxon or "-"))


if __name__ == "__main__":
    main()
