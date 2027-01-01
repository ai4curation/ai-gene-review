"""Report uS14 tree positions, release-alignment coverage and current assignments."""
from collections import Counter
import csv
import sys

import requests

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR19836"
# PAINT nodes and the two plant clades anchored by experimental structures.
NODES = ("PTN000457003", "PTN000457005", "PTN000457072",
         "PTN008571424", "PTN008571429")
ANCHORS = {"O60783", "P10663", "P0AG59", "P06507", "P56804", "Q9SMX4",
           "O31587", "P12878", "Q9X8K9", "A0A078I240", "A0A3P6CJX7",
           "A0A0M4JJJ3", "O21035"}


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    human = tree.find_leaf("UniProtKB:O60783")
    embedded = embed_row(alignment[human], sequences[tree.nodes[human].long_id])
    site = column_of_position(embedded, 108)
    if site is None or not embedded[site][1] or alignment[human][site] != "R":
        raise ValueError("Human Arg108 is not unambiguously aligned")
    short_form = alignment[tree.find_leaf("UniProtKB:P12878")]
    columns = [i for i, aa in enumerate(short_form) if aa.isalpha()]
    # Include every model missing all but at most one column of the short form.
    covered = {node: sum(row[i].isalpha() for i in columns)
               for node, row in alignment.items()}
    selected = ANCHORS | {tree.leaf(node).accession for node, count in covered.items()
                          if count <= 1}
    response = requests.get("https://rest.uniprot.org/uniprotkb/accessions",
                            params={"accessions": ",".join(sorted(selected)),
                                    "format": "json", "fields": "accession,gene_names,organism_name,xref_panther"},
                            timeout=60)
    response.raise_for_status()
    records = {entry["primaryAccession"]: entry for entry in response.json()["results"]}
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(("record", "accession_or_node", "organism_or_taxon", "gene_or_leaves",
                  "leaf_or_subfamilies", "subfamily_19", "subfamily_UniProt",
                  "length_19", "covered_of_short_form_columns", f"human_R108_alignment_col_{site + 1}", "clades"))
    for ptn in NODES:
        an = tree.an_of[ptn]
        leaves = tree.leaves_below(an)
        subfamilies = sorted({tree.subfamily_of[leaf] for leaf in leaves})
        site_counts = Counter(alignment[leaf][site] for leaf in leaves)
        residues = "|".join(f"{aa}={count}" for aa, count in sorted(site_counts.items()))
        out.writerow(("clade", ptn, tree.nodes[an].taxon, len(leaves),
                      "|".join(subfamilies), ".", ".", ".", ".", residues, "."))
    for acc in sorted(selected):
        node = tree.find_leaf("UniProtKB:" + acc)
        entry = records[acc]
        gene_names = entry.get("genes") or [{}]
        gene = gene_names[0].get("geneName", {}).get("value", "")
        if not gene:
            gene = tree.leaf(node).gene_id
        assignments = sorted(r["id"] for r in entry.get("uniProtKBCrossReferences", [])
                             if r["database"] == "PANTHER" and ":SF" in r["id"])
        clades = [p for p in NODES if tree.is_ancestor(tree.an_of[p], node)]
        length = len(sequences[tree.nodes[node].long_id])
        out.writerow(("member", acc, entry["organism"]["scientificName"], gene,
                      tree.ptn_of[node], tree.subfamily_of[node], "|".join(assignments),
                      length, f"{covered[node]}/{len(columns)}", alignment[node][site], "|".join(clades)))


if __name__ == "__main__":
    main()
