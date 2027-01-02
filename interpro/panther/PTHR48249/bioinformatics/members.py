"""Join the pinned PTHR48249 tree and alignment to current UniProt domain records."""
import csv
from itertools import batched
from pathlib import Path
import sys

import requests
from ai_gene_review.etl.panther_release import PantherRelease, pairwise_alignment_stats

family = "PTHR48249"
release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
tree = release.tree(family)
alignment = release.alignment(family)
human = alignment[tree.find_leaf("UniProtKB:Q9UHV7")]
leaves = sorted((tree.leaf(node).accession, node) for node in tree.leaves_below(tree.root))
records = {}
for batch in batched(leaves, 50):
    response = requests.get(
        "https://rest.uniprot.org/uniprotkb/accessions",
        params={
            "accessions": ",".join(accession for accession, _ in batch),
            "fields": "accession,organism_name,gene_names,protein_name,xref_interpro,xref_panther,length",
            "format": "json",
        },
        timeout=60,
    )
    response.raise_for_status()
    for record in response.json()["results"]:
        records[record["primaryAccession"]] = record

out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
out.writerow(["accession", "organism", "node", "subfamily_19", "gene", "name", "current_subfamily",
              "interpro", "current_length", "overlap_with_Q9UHV7", "identity", "coverage_of_Q9UHV7"])
for accession, node in leaves:
    record = records.get(accession, {})
    refs = record.get("uniProtKBCrossReferences", [])
    domains = sorted(x["id"] for x in refs if x["database"] == "InterPro")
    subfamilies = sorted(x["id"] for x in refs if x["database"] == "PANTHER" and ":SF" in x["id"])
    names = record.get("proteinDescription", {})
    options = [names.get("recommendedName", {}), *names.get("submissionNames", [])]
    name = next((n["fullName"]["value"] for n in options if "fullName" in n), "unreported")
    genes = [g["geneName"]["value"] for g in record.get("genes", []) if "geneName" in g]
    stats = pairwise_alignment_stats(human, alignment[node])
    out.writerow([accession, record.get("organism", {}).get("scientificName", tree.leaf(node).organism),
                  tree.ptn_of[node], tree.subfamily_of[node], "|".join(genes) or "unreported", name,
                  "|".join(subfamilies) or "unreported", "|".join(domains) or "unreported",
                  record.get("sequence", {}).get("length", "unreported"), stats.aligned,
                  f"{stats.identity:.3f}", f"{stats.coverage_of_self:.3f}"])
