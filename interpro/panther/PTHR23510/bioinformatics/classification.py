"""Look up reviewed family representatives and the yeast channel studied by Wang et al."""
import csv
from pathlib import Path
import sys

import requests
from ai_gene_review.etl.panther_release import PantherRelease

folder = Path(__file__).resolve().parents[1]
family = "PTHR23510"
with (folder / f"{family}-entries.csv").open() as stream:
    accessions = {row["id"] for row in csv.DictReader(stream)}
# Saccharomyces YCR023C and the E. coli YajR seed on the root PAINT row.
accessions.update(["P25351", "P77726"])
release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
query = {"accessions": ",".join(sorted(accessions)), "format": "json", "size": 100,
         "fields": "accession,gene_names,xref_panther,xref_pfam"}
response = requests.get("https://rest.uniprot.org/uniprotkb/accessions", params=query, timeout=45)
response.raise_for_status()
records = {r["primaryAccession"]: r for r in response.json()["results"]}
assert records.keys() == accessions
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["accession", "gene names", "PANTHER 19.0", "current UniProt PANTHER", "Pfam"])
for accession, item in sorted(records.items()):
    genes = item.get("genes", [])
    names = [n["value"] for g in genes for k in ("orderedLocusNames", "synonyms", "orfNames")
             for n in g.get(k, [])]
    names = [g["geneName"]["value"] for g in genes if "geneName" in g] + names
    xrefs = item["uniProtKBCrossReferences"]
    current = sorted(r["id"] for r in xrefs if r["database"] == "PANTHER" and ":SF" in r["id"])
    domains = sorted(r["id"] for r in xrefs if r["database"] == "Pfam")
    assignments = [release.tree(fid).subfamily_of[node] for fid, node in release.locate_accession(accession)]
    writer.writerow([accession, "|".join(names) or "unavailable", "|".join(assignments) or "unavailable",
                     "|".join(current) or "unavailable", "|".join(domains) or "unavailable"])
