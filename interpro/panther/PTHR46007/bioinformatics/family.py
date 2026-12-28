"""Compare PANTHER 19 tree assignments to current protein domains and the human MED12 alignment."""
import csv
from pathlib import Path
import sys

import requests
from ai_gene_review.etl.panther_release import PantherRelease, pairwise_alignment_stats

family = "PTHR46007"
release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
tree = release.tree(family)
aligned = release.alignment(family)
anchor = tree.find_leaf("UniProtKB:Q93074")
leaves = sorted((tree.leaf(a).accession, a) for a in tree.leaves_below(tree.root))
records = {}
for i in range(0, len(leaves), 50):
    accessions = ",".join(acc for acc, _ in leaves[i:i+50])
    response = requests.get("https://rest.uniprot.org/uniprotkb/accessions",
                            params={"accessions": accessions, "format": "json",
                                    "fields": "accession,gene_names,protein_name,organism_name,xref_panther,xref_interpro,length"},
                            timeout=45)
    response.raise_for_status()
    for row in response.json()["results"]:
        records[row["primaryAccession"]] = row

writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["accession","organism","leaf","subfamily19","symbol","protein","current subfamily",
                 "InterPro signatures","UniProt length","overlapping MSA columns with Q93074",
                 "fraction identical on overlap","fraction of human MSA row covered"])
for acc, an in leaves:
    row = records.get(acc, {})
    crossrefs = row.get("uniProtKBCrossReferences", [])
    subfamilies = sorted(x["id"] for x in crossrefs if x["database"] == "PANTHER" and ":SF" in x["id"])
    domains = sorted(x["id"] for x in crossrefs if x["database"] == "InterPro")
    protein = row.get("proteinDescription", {})
    names = [protein.get("recommendedName", {})] + protein.get("submissionNames", [])
    name = next((n["fullName"]["value"] for n in names if "fullName" in n), "")
    genes = [g["geneName"]["value"] for g in row.get("genes", []) if "geneName" in g]
    stats = pairwise_alignment_stats(aligned[anchor], aligned[an])
    writer.writerow([acc, row.get("organism", {}).get("scientificName", tree.leaf(an).organism),
                     tree.ptn_of[an], tree.subfamily_of[an], "|".join(genes) or "unreported",
                     name or "unreported", "|".join(subfamilies) or "unreported",
                     "|".join(domains) or "unreported", row.get("sequence", {}).get("length", "unreported"),
                     stats.aligned, f"{stats.identity:.3f}", f"{stats.coverage_of_self:.3f}"])
