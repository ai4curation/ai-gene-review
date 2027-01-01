"""Verify the Reactome records behind the MYBPC1/2/3 cytosol annotations."""
import csv
from functools import cache
from pathlib import Path
import sys
import requests

api = "https://reactome.org/ContentService/data/"
session = requests.Session()


@cache
def fetch(path):
    response = session.get(api + path, timeout=20)
    response.raise_for_status()
    return response.json()


def objects(record, relation):
    return [child for child in record.get(relation, []) if isinstance(child, dict)]


def compartments(record):
    return "|".join("GO:" + loc["accession"] for loc in objects(record, "compartment"))


ROOT = Path(__file__).resolve().parents[4]
GENES = ("MYBPC1", "MYBPC2", "MYBPC3")
set_record = fetch("query/R-HSA-390553")
m_disk = fetch("query/R-HSA-390586")
if set_record["stId"] not in {c["stId"] for c in objects(m_disk, "hasComponent")}:
    raise ValueError("The M disk complex no longer includes the MyBP-C set.")
members = {}
for member in objects(set_record, "hasMember"):
    protein = fetch("query/" + member["stId"])
    accession = protein.get("referenceEntity", {}).get("identifier")
    members[accession] = protein

writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["symbol", "UniProt", "event", "event name", "role",
                 "participant", "participant name", "component", "component name",
                 "member set", "set class", "peptide", "species", "peptide compartment"])
for gene in GENES:
    goa = ROOT / "genes" / "human" / gene / f"{gene}-goa.tsv"
    with goa.open() as f:
        rows = sorted(csv.DictReader(f, delimiter="\t"), key=lambda row: row["REFERENCE"])
    for row in rows:
        if row["GO TERM"] != "GO:0005829" or not row["REFERENCE"].startswith("Reactome:"):
            continue
        accession = row["GENE PRODUCT ID"]
        protein = members[accession]
        event_id = row["REFERENCE"].split(":", 1)[1]
        event = fetch("query/" + event_id)
        matched = {hit["peDbId"] for hit in fetch("participants/" + event_id)
                   if any(ref.get("identifier") == accession for ref in hit.get("refEntities", []))}
        seen = set()
        for role in ["input", "output"]:
            for entry in objects(event, role):
                if entry["dbId"] not in matched:
                    continue
                participant = fetch("query/" + entry["stId"])
                if m_disk["stId"] not in {c["stId"] for c in objects(participant, "hasComponent")}:
                    raise ValueError(f"Inspect updated complex {participant['stId']}.")
                seen.add(participant["dbId"])
                writer.writerow([row["SYMBOL"], accession, event["stIdVersion"],
                                 event["displayName"], role, participant["stIdVersion"],
                                 participant["displayName"], m_disk["stIdVersion"], m_disk["displayName"],
                                 set_record["stIdVersion"], set_record["schemaClass"], protein["stIdVersion"],
                                 protein["speciesName"], compartments(protein)])
        if not matched or seen != matched:
            raise ValueError(f"Untraced Reactome participants for {event_id} and {accession}.")
