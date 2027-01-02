"""Compare all human release-19 family leaves to current Swiss-Prot cross-references."""
import csv
from pathlib import Path
import sys
import requests
from ai_gene_review.etl.panther_release import PantherRelease

family = "PTHR24214"
release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
tree = release.tree(family)
human = {tree.leaf(n).accession: tree.subfamily_of[n]
         for n, entry in tree.nodes.items() if entry.event == "LEAF" and tree.leaf(n).organism == "HUMAN"}
query = " OR ".join(f"accession:{acc}" for acc in sorted(human))
response = requests.get("https://rest.uniprot.org/uniprotkb/search",
                        params={"query": f"(({query}) OR xref:panther-{family}) AND organism_id:9606 AND reviewed:true",
                                "size": 500, "format": "json"}, timeout=30)
response.raise_for_status()
if response.links.get("next"):
    raise ValueError("Incomplete UniProt result")
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["accession", "gene", "release-19 subfamily", "current PANTHER",
                 "Pfam domains", "reviewed entry"])
for entry in sorted(response.json()["results"], key=lambda obj: obj["primaryAccession"]):
    acc = entry["primaryAccession"]
    xrefs = entry["uniProtKBCrossReferences"]
    panther = sorted(x["id"] for x in xrefs if x["database"] == "PANTHER")
    pfam = sorted(x["id"] for x in xrefs if x["database"] == "Pfam")
    writer.writerow([acc, entry["genes"][0]["geneName"]["value"], human.get(acc, "absent"),
                     ",".join(panther), ",".join(pfam), entry["uniProtkbId"]])
