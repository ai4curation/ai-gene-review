"""Compare PANTHER 19.0 tree placements with current UniProt domain and subfamily records."""
import csv
from collections import Counter, defaultdict
from functools import reduce
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR13869"
DIRECTORY = Path(__file__).resolve().parent
PAINT_NODES = ("PTN008350251", "PTN002676797", "PTN002676820", "PTN002676778", "PTN002676768", "PTN000355786")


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
            "fields": "accession,gene_primary,organism_name,xref_panther,xref_pfam,ft_transmem,ft_signal,ft_carbohyd"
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
    anchor = tree.find_leaf("UniProtKB:P25189")
    protein = release.sequences(FAMILY)[tree.nodes[anchor].long_id]
    embedding = embed_row(alignment[anchor], protein)
    column = column_of_position(embedding, 122)
    if protein[121] != "N" or column is None or not embedding[column][1]:
        raise ValueError("Human P0 precursor Asn122 does not map unambiguously")
    leaves = tree.leaves_below(tree.root)
    entries = records(sorted({tree.leaf(node).accession for node in leaves}))
    anchor_features = []
    for feature in entries["P25189"].get("features", []):
        if feature["type"] not in {"Signal", "Glycosylation"}:
            continue
        location = feature["location"]
        evidence = "|".join(sorted({item["evidenceCode"] for item in feature.get("evidences", [])}))
        anchor_features.append(("P25189", feature["type"], location["start"]["value"],
                                location["end"]["value"], feature.get("description") or "none listed",
                                evidence or "none listed"))
    table("anchor-features.tsv", ("accession", "feature", "start", "end", "description", "evidence"),
          anchor_features)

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
        gain = next((ptn for ptn in PAINT_NODES if tree.is_ancestor(tree.an_of[ptn], node)), "")
        members.append((leaf.accession, leaf.organism, pinned_sf, tree.ptn_of[node], gain or "outside",
                        entry.get("organism", {}).get("scientificName", ""), gene, "|".join(sorted(subfamilies)),
                        subfamilies.get(pinned_sf, ""), tm,
                        "|".join(sorted(f"{k}:{v}" for k, v in domains.items())), "found" if entry else "not returned",
                        alignment[node][column].upper()))
        groups[pinned_sf].append(node)

    table("members.tsv", ("accession", "species", "tree_subfamily", "leaf", "deepest_paint_gain", "organism",
                          "gene", "record_subfamilies", "subfamily_name", "tm_features", "pfam", "record", "MPZ_N122_column"), sorted(members))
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
                              "records_found", "with_tm_features", "pfam_counts", "MPZ_N122_column"), subfamily_rows)


if __name__ == "__main__":
    main()
