"""Retrieve human MRPS17 interaction pairs for PMID 32814053 from IntAct."""
import csv
import sys
import requests

writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["PMID", "partner", "participant A", "participant B", "assay", "expansion method", "IntAct ID"])
page = 0
pairs = set()
while True:
    response = requests.post("https://www.ebi.ac.uk/intact/ws/interaction/list",
                             params={"query": "Q9Y2R5", "pageSize": 200, "page": page, "draw": 1}, timeout=60)
    response.raise_for_status()
    result = response.json()
    for record in result["data"]:
        if record["negative"] or (str(record["taxIdA"]), str(record["taxIdB"])) != ("9606", "9606"):
            continue
        a, b = record["uniqueIdA"], record["uniqueIdB"]
        if record["publicationPubmedIdentifier"] != "32814053" or "Q9Y2R5" not in (a, b):
            continue
        partner = b if a == "Q9Y2R5" else a
        if partner in {"O76024", "P28799"}:
            pairs.add(("32814053", partner, a, b, record["detectionMethod"], record["expansionMethod"] or "none", record["ac"]))
    page += 1
    if page * 200 >= result["recordsFiltered"]:
        break
if {r[1] for r in pairs} != {"O76024", "P28799"}:
    raise ValueError("An imported pair is absent from the response")
writer.writerows(sorted(pairs))
