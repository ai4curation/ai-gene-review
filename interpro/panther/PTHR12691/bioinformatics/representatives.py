"""Compare representative MED23 homologs in the PANTHER 19 tree with current UniProt assignments."""
import csv
from pathlib import Path
import sys
import requests
from ai_gene_review.etl.panther_release import PantherRelease

tree = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite")).tree("PTHR12691")
leaves = {}
for an, node in tree.nodes.items():
    if not node.long_id:
        continue
    organism, _, protein = node.long_id.split("|", 2)
    if tree.subfamily_of[an].endswith(":SF11") or organism in {"HUMAN", "MOUSE", "ARATH", "DROME", "SCHPO", "YEAST", "DICDI", "CAEEL", "BRANA", "BRACM"}:
        leaves[protein.split("=", 1)[1]] = (organism, tree.subfamily_of[an], tree.ptn_of[an])
response = requests.get("https://rest.uniprot.org/uniprotkb/accessions",
                        params={"accessions": ",".join(sorted(leaves)), "format":"json",
                                "fields":"accession,gene_names,xref_panther,xref_interpro,length"}, timeout=35)
response.raise_for_status()
records = {r["primaryAccession"]: r for r in response.json()["results"]}
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["accession", "organism", "PANTHER 19 subfamily", "leaf", "current symbol", "UniProt subfamily", "length", "InterPro signatures"])
for accession, (organism, sf, ptn) in sorted(leaves.items()):
    record = records.get(accession, {})
    genes = [g["geneName"]["value"] for g in record.get("genes",[]) if "geneName" in g]
    families = [r["id"] for r in record.get("uniProtKBCrossReferences",[]) if r["database"]=="PANTHER" and ":SF" in r["id"]]
    signatures = sorted(r["id"] for r in record.get("uniProtKBCrossReferences", []) if r["database"] == "InterPro")
    writer.writerow([accession, organism, sf, ptn, "|".join(genes) or "unavailable", "|".join(families) or "unavailable", record.get("sequence", {}).get("length", ""), "|".join(signatures)])
