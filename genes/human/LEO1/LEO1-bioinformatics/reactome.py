"""Group LEO1-containing Reactome event participants by their annotated compartment."""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

import requests

gene = Path(__file__).resolve().parents[1]
with (gene / "LEO1-goa.tsv").open() as source:
    events = sorted({r["REFERENCE"].split(":", 1)[1] for r in csv.DictReader(source, delimiter="\t")
                     if r["REFERENCE"].startswith("Reactome:") and r["GO TERM"] == "GO:0005654"})
print("# Reactome ContentService /data/participants/{event}. Counts are physical participants containing the human UniProt reference, grouped by compartment.")
out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
out.writerow(["Reactome event", "human protein", "physical participants", "compartment", "source"])
for event in events:
    url = "https://reactome.org/ContentService/data/participants/" + event
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    grouped = defaultdict(set)
    for participant in response.json():
        if any(ref.get("identifier") == "Q8WVC0" for ref in participant.get("refEntities", [])):
            site = re.search(r"\[([^\]]+)\]$", participant["displayName"])
            if site is None:
                raise ValueError(f"Missing compartment for {event}: {participant['displayName']}")
            grouped[site[1]].add(participant["peDbId"])
    for site in sorted(grouped):
        out.writerow([event, "UniProtKB:Q8WVC0", len(grouped[site]), site, url])
