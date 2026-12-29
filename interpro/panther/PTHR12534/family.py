"""Compare the three PAINT gains with release 19.0 leaf paths, alignment and organelle records."""
from collections import Counter
import csv
import sys

import requests

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR12534"
# PAINT gains, their daughter clades, and the branches used to distinguish plastid and mitochondrial copies.
NODES = (
    "PTN000283441", "PTN000283442", "PTN000283443", "PTN000283444",
    "PTN000283499", "PTN008340782", "PTN002288504", "PTN002288505",
    "PTN008539352", "PTN008539354", "PTN000969656", "PTN008539357",
)


def uniprot_records(accessions):
    result = {}
    for offset in range(0, len(accessions), 60):
        batch = accessions[offset:offset + 60]
        response = requests.get(
            "https://rest.uniprot.org/uniprotkb/accessions",
            params={"accessions": ",".join(batch), "format": "json"},
            timeout=90,
        )
        response.raise_for_status()
        for entry in response.json()["results"]:
            result[entry["primaryAccession"]] = entry
    return result


def counts(values):
    return "|".join(f"{key}={n}" for key, n in sorted(Counter(values).items()))


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    msa = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    records = uniprot_records(sorted(tree.leaf(node).accession for node in msa))
    bacteria = tree.find_leaf("UniProtKB:P0A7V0")
    columns = [i for i, aa in enumerate(msa[bacteria]) if aa.isalpha()]
    human = tree.find_leaf("UniProtKB:Q9Y399")
    embedded = embed_row(msa[human], sequences[tree.nodes[human].long_id])
    human_sequence = sequences[tree.nodes[human].long_id]
    encoding = {}
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(("type", "id", "organism_or_taxon", "gene_or_species_count", "ptn_or_leaf_count",
                  "pinned_subfamily", "uniprot_subfamily", "genome", "length", "aligned_E_coli_columns", "clades",
                  "anchor_position", "anchor_residue", "anchor_column"))
    for node in sorted(msa, key=lambda n: tree.leaf(n).accession):
        leaf = tree.leaf(node)
        record = records.get(leaf.accession, {})
        names = [g["geneName"]["value"] for g in record.get("genes", []) if "geneName" in g]
        subfamilies = sorted(x["id"] for x in record.get("uniProtKBCrossReferences", [])
                             if x["database"] == "PANTHER" and ":SF" in x["id"])
        locations = sorted(x["geneEncodingType"] for x in record.get("geneLocations", []))
        encoding[node] = "|".join(locations) if locations else ("unspecified" if record else "unmapped")
        lineage = [ptn for ptn in NODES if tree.is_ancestor(tree.an_of[ptn], node)]
        ncols = sum(msa[node][i].isalpha() for i in columns)
        out.writerow(("member", leaf.accession, leaf.organism, "|".join(names) or leaf.gene_id,
                      tree.ptn_of[node], tree.subfamily_of[node], "|".join(subfamilies) or ".",
                      encoding[node], len(sequences[tree.nodes[node].long_id]), f"{ncols}/{len(columns)}",
                      "|".join(lineage), ".", ".", "."))
    for ptn in NODES:
        node = tree.an_of[ptn]
        leaves = tree.leaves_below(node)
        out.writerow(("clade", ptn, tree.nodes[node].taxon or ".", len({tree.leaf(n).organism for n in leaves}),
                      len(leaves), counts(tree.subfamily_of[n] for n in leaves), ".",
                      counts(encoding[n] for n in leaves), ".", ".", ".", ".", ".", "."))

    # The structural contact is Asn201. Show its tandem-Asn context and both
    # flanks so readers can check whether a family column identifies this Asn.
    for position in range(199, 206):
        col = column_of_position(embedded, position)
        if col is None:
            result = "no assigned column"
        else:
            unique = "unique" if embedded[col][1] else "ambiguous"
            result = f"column {col + 1} ({unique})"
        out.writerow(("human_site", "Q9Y399", "HUMAN", "MRPS2", tree.ptn_of[human],
                      tree.subfamily_of[human], ".", ".", ".", ".", ".", position, human_sequence[position - 1], result))


if __name__ == "__main__":
    main()
