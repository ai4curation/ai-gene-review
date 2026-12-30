"""Map the human LMX1A Arg199 site and verify representative subfamily assignments."""
import csv
from collections import Counter, defaultdict
from functools import reduce
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR24208"
DIRECTORY = Path(__file__).resolve().parent


def records(accessions):
    session = requests.Session()
    session.mount("https://", HTTPAdapter(max_retries=Retry(
        total=3, backoff_factor=1, status_forcelist=(429, 500, 502, 503, 504))))
    entries = {}
    for start in range(0, len(accessions), 30):
        batch = accessions[start:start + 30]
        response = session.get("https://rest.uniprot.org/uniprotkb/search", params={
            "query": " OR ".join("accession:" + accession for accession in batch),
            "format": "json", "size": 120,
            "fields": "accession,gene_names,organism_name,xref_panther,xref_pfam",
        }, timeout=90)
        response.raise_for_status()
        for entry in response.json()["results"]:
            entries[entry["primaryAccession"]] = entry
    return entries


def xrefs(entry, database):
    return {ref["id"]: next((p["value"] for p in ref.get("properties", [])
                             if p["key"] == "EntryName"), "")
            for ref in entry.get("uniProtKBCrossReferences", []) if ref["database"] == database}


def table(name, fields, rows):
    with (DIRECTORY / name).open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(fields)
        writer.writerows(rows)


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    msa = release.alignment(FAMILY)
    anchor = tree.find_leaf("UniProtKB:Q8TE12")
    sequences = release.sequences(FAMILY)
    sequence = sequences[tree.nodes[anchor].long_id]
    mapping = embed_row(msa[anchor], sequence)
    column = column_of_position(mapping, 199)
    if sequence[198] != "R" or column is None or not mapping[column][1]:
        raise ValueError("Cannot anchor Arg199 of human LMX1A in the release alignment")
    domain_columns = [column_of_position(mapping, pos) for pos in range(195, 255)]
    if any(col is None for col in domain_columns):
        raise ValueError("Incomplete anchor homeobox in the alignment")
    leaves = tree.leaves_below(tree.root)
    entries = records(sorted({tree.leaf(n).accession for n in leaves}))
    groups = defaultdict(list)
    members = []
    for node in leaves:
        leaf = tree.leaf(node)
        sf = tree.subfamily_of[node]
        entry = entries.get(leaf.accession, {})
        subfamilies = {acc: name for acc, name in xrefs(entry, "PANTHER").items() if ":SF" in acc}
        genes = entry.get("genes") or [{}]
        gene = genes[0].get("geneName", {}).get("value")
        if not gene:
            gene = next((g["value"] for g in genes[0].get("orfNames", [])), "")
        pfam = xrefs(entry, "Pfam")
        status = entry.get("entryType", "not returned")
        coverage = sum(msa[node][col].isalpha() for col in domain_columns)
        aligned_residue = msa[node][column].upper()
        row = (leaf.accession, tree.ptn_of[node], sf, entry.get("organism", {}).get("scientificName", ""),
               gene, "|".join(sorted(subfamilies)), subfamilies.get(sf, ""),
               "|".join(sorted(pfam)), status, len(sequences[tree.nodes[node].long_id]), coverage, aligned_residue if aligned_residue.isalpha() else "gap")
        members.append(row)
        groups[sf].append((node, row))
    table("members.tsv", ("accession", "leaf", "release_subfamily", "organism", "gene", "record_subfamilies",
                          "subfamily_name", "pfam", "record_type", "release_length", "covered_HD_positions", "LMX1A_R199_column"), sorted(members))
    summaries = []
    for sf, pairs in sorted(groups.items()):
        nodes, rows = zip(*pairs)
        ancestor = reduce(tree.mrca, nodes)
        domains = Counter(domain for row in rows for domain in row[7].split("|") if domain)
        residues = Counter(row[-1] for row in rows)
        summaries.append((sf, len(rows), tree.ptn_of[ancestor], len(tree.leaves_below(ancestor)),
                          sum("UniProtKB" in r[8] for r in rows), domains["PF00046"], domains["PF00412"],
                          "|".join(f"{res}:{count}" for res, count in sorted(residues.items()))))
    table("subfamilies.tsv", ("subfamily", "leaves", "mrca", "descendants", "active_records", "PF00046",
                              "PF00412", "LMX1A_R199_column"), summaries)


if __name__ == "__main__":
    main()
