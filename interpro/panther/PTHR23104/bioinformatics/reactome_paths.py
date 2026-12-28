"""Print one physical participant path to human MCFD2 for each imported Reactome event."""
import csv
from functools import lru_cache
from pathlib import Path
import sys
import requests

root = Path(__file__).resolve().parents[4]
session = requests.Session()

@lru_cache(maxsize=None)
def record(stable_id):
    url = "https://reactome.org/ContentService/data/query/" + str(stable_id)
    response = session.get(url, timeout=30)
    response.raise_for_status()
    return response.json()

def priority(node):
    name = node["displayName"].lower()
    return next((i for i, word in enumerate(("mcfd2", "lman1", "cargo", "receptor", "copii")) if word in name), 5)

def path_to_target(node, ancestors):
    accession = node.get("stId")
    if not accession or accession in ancestors:
        return None
    kind = node["schemaClass"]
    if kind == "EntityWithAccessionedSequence" and "MCFD2" not in node["displayName"]:
        return None
    if kind not in ("Complex", "DefinedSet", "CandidateSet", "Polymer", "EntityWithAccessionedSequence"):
        return None
    data = record(accession)
    current = accession + " " + data["displayName"]
    reference = data.get("referenceEntity", {})
    if isinstance(reference, int):
        reference = record(reference)
    if reference.get("identifier") == "Q8NI22" or "Q8NI22" in reference.get("displayName", ""):
        return [current]
    children = [child for key in ("hasComponent", "hasMember", "hasCandidate", "repeatedUnit") for child in data.get(key, [])]
    children = [record(child) if isinstance(child, int) else child for child in children]
    for child in sorted(children, key=priority):
        path = path_to_target(child, ancestors | {accession})
        if path:
            return [current, *path]
    return None

with (root / "genes/human/MCFD2/MCFD2-goa.tsv").open() as infile:
    event_ids = {row["REFERENCE"].split(":")[1] for row in csv.DictReader(infile, delimiter="\t") if row["REFERENCE"].startswith("Reactome:")}
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["event", "reaction", "side", "path to human MCFD2"])
for stable_id in sorted(event_ids):
    event = record(stable_id)
    for side in ("input", "output"):
        nodes = [record(x) if isinstance(x, int) else x for x in event.get(side, [])]
        for node in sorted(nodes, key=priority):
            path = path_to_target(node, set())
            if path:
                writer.writerow([stable_id, event["displayName"], side, " > ".join(path)])
                break
    for catalyst in event.get("catalystActivity", []):
        activity = record(catalyst if isinstance(catalyst, int) else catalyst["dbId"])
        node = activity.get("physicalEntity")
        if node:
            path = path_to_target(record(node) if isinstance(node, int) else node, set())
            if path:
                writer.writerow([stable_id, event["displayName"], "catalyst", " > ".join(path)])
    sys.stdout.flush()
