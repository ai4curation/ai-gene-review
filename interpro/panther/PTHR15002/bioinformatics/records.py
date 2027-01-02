"""Retrieve the reviewed donor localization and Reactome event compartments."""
import re

import requests

def get(url):
    response = requests.get(url, timeout=30, headers={"Accept": "application/json"})
    response.raise_for_status()
    return response.json()

for ac in ("Q9Y4W2", "A2BE28"):
    data = get(f"https://rest.uniprot.org/uniprotkb/{ac}.json")
    for comment in data["comments"]:
        if comment["commentType"] == "SUBCELLULAR LOCATION":
            for entry in comment.get("subcellularLocations", []):
                loc = entry["location"]
                sources = [f"{e['source']}:{e['id']}" for e in loc.get("evidences", []) if "id" in e]
                print(ac, loc["id"], loc["value"], ", ".join(sources), sep="\t")
            for note in comment.get("note", {}).get("texts", []):
                print(ac, "location note", note["value"], sep="\t")
for sid in ("R-HSA-6791218", "R-HSA-6791219"):
    event = get(f"https://reactome.org/ContentService/data/query/{sid}")
    print(sid, event["displayName"], ", ".join(c["displayName"] for c in event["compartment"]), sep="\t")
for ac in ("Q5AY08", "A0A1S4DQU4"):
    data = get(f"https://rest.uniprot.org/uniprotkb/{ac}.json")
    if "inactiveReason" in data:
        record = data["inactiveReason"]
        print(ac, record["inactiveReasonType"], record["deletedReason"], sep="\t")
    else:
        seq = data["sequence"]["value"]
        hits = [str(m.start() + 1) for m in re.finditer(r"RH...H", seq)]
        print(ac, f"length={len(seq)}", "RHxxxH starts=" + (",".join(hits) or "none"), sep="\t")
data = get("https://rest.uniprot.org/uniprotkb/Q9Y4W2.json")
for comment in data["comments"]:
    if comment["commentType"] == "SUBUNIT":
        print("Q9Y4W2", "SUBUNIT", comment["texts"][0]["value"], sep="\t")
