"""Compare PANTHER 19.0 tree placements with current UniProt domain and subfamily records."""
import csv
from collections import Counter, defaultdict
from functools import reduce
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR23288"
DIRECTORY = Path(__file__).resolve().parent
JUNCTION_NODES = ("PTN002760867", "PTN002760875")


def table(name, header, rows):
    with (DIRECTORY / name).open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def records(accessions):
    session = requests.Session()
    session.mount("https://", HTTPAdapter(max_retries=Retry(
        total=3, backoff_factor=1, status_forcelist=(429, 500, 502, 503, 504))))
    result = {}
    for start in range(0, len(accessions), 32):
        query = " OR ".join("accession:" + acc for acc in accessions[start:start + 32])
        response = session.get("https://rest.uniprot.org/uniprotkb/search", params={
            "query": query, "format": "json", "size": 100,
            "fields": "accession,gene_primary,organism_name,xref_panther,xref_pfam,ft_transmem"
        }, timeout=90)
        response.raise_for_status()
        for entry in response.json()["results"]:
            result[entry["primaryAccession"]] = entry
    return result


def crossrefs(entry, database):
    return {ref["id"]: next((prop["value"] for prop in ref["properties"]
                             if prop["key"] == "EntryName"), "")
            for ref in entry.get("uniProtKBCrossReferences", []) if ref["database"] == database}


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    anchor = tree.find_leaf("UniProtKB:Q16625")
    protein = release.sequences(FAMILY)[tree.nodes[anchor].long_id]
    embedding = embed_row(alignment[anchor], protein)
    column = column_of_position(embedding, 408)
    if protein[407] != "S" or column is None or not embedding[column][1]:
        raise ValueError("Human occludin Ser408 does not map unambiguously")
    leaves = tree.leaves_below(tree.root)
    entries = records(sorted({tree.leaf(node).accession for node in leaves}))
    groups = defaultdict(list)
    members = []
    for node in leaves:
        leaf = tree.leaf(node)
        entry = entries.get(leaf.accession, {})
        domains = crossrefs(entry, "Pfam")
        subfamilies = {sf: name for sf, name in crossrefs(entry, "PANTHER").items() if ":SF" in sf}
        pinned_sf = tree.subfamily_of[node]
        gene = next((g["geneName"]["value"] for g in entry.get("genes", []) if "geneName" in g), "")
        tm = sum(f["type"] == "Transmembrane" for f in entry.get("features", [])) if entry else ""
        blocked = next((ptn for ptn in JUNCTION_NODES if tree.is_ancestor(tree.an_of[ptn], node)), "")
        members.append((leaf.accession, leaf.organism, pinned_sf, tree.ptn_of[node], blocked or "neither",
                        entry.get("organism", {}).get("scientificName", ""), gene, "|".join(sorted(subfamilies)),
                        subfamilies.get(pinned_sf, ""), tm,
                        "|".join(sorted(f"{k}:{v}" for k, v in domains.items())), "found" if entry else "not returned",
                        alignment[node][column].upper()))
        groups[pinned_sf].append(node)

    table("members.tsv", ("accession", "species", "tree_subfamily", "leaf", "junction_node", "organism",
                          "gene", "record_subfamilies", "subfamily_name", "tm_features", "pfam", "record", "OCLN_S408_column"), sorted(members))
    subfamily_rows = []
    for sf, nodes in sorted(groups.items()):
        ancestor = reduce(tree.mrca, nodes)
        root_sets = [node for node in tree.nodes if
                     all(tree.subfamily_of[n] == sf for n in tree.leaves_below(node)) and
                     (tree.nodes[node].parent is None or
                      any(tree.subfamily_of[n] != sf for n in tree.leaves_below(tree.nodes[node].parent)))]
        rows = [row for row in members if row[2] == sf]
        domains = Counter(domain for row in rows for domain in row[10].split("|") if domain)
        site_counts = Counter(row[12] for row in rows)
        subfamily_rows.append((sf, len(nodes), tree.ptn_of[ancestor], len(tree.leaves_below(ancestor)),
                               "|".join(sorted(tree.ptn_of[n] + ":" + str(len(tree.leaves_below(n))) for n in root_sets)),
                               sum(r[11] == "found" for r in rows), sum(isinstance(r[9], int) and r[9] > 0 for r in rows),
                               "|".join(f"{d}={n}" for d, n in sorted(domains.items())),
                               "|".join(f"{aa}:{n}" for aa, n in sorted(site_counts.items()))))
    table("subfamilies.tsv", ("subfamily", "leaves", "mrca", "descendants", "maximal_exclusive_nodes",
                              "records_found", "with_tm_features", "pfam_counts", "OCLN_S408_column"), subfamily_rows)


if __name__ == "__main__":
    main()
