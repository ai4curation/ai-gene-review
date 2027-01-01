"""Extract the relevant identifiers and participants from the native database records."""
import csv
from pathlib import Path
import requests

REACTOME = "https://reactome.org/ContentService/data/query/"
ENSEMBL = "https://rest.ensembl.org/xrefs/id/ENSRNOP00000075327?content-type=application/json"


def get(url):
    response = requests.get(url, headers={"Accept": "application/json", "Content-Type": "application/json"}, timeout=40)
    response.raise_for_status()
    return response.json()


def records():
    event_url = REACTOME + "R-HSA-6799581"
    event = get(event_url)
    for role in ("input", "output"):
        for entity in event[role]:
            # Reactome expands the first occurrence and uses integer IDs for repeats.
            if isinstance(entity, int):
                continue
            field = "consumedByEvent" if role == "input" else "producedByEvent"
            occurrences = entity.get(field, []).count(event["dbId"])
            yield "R-HSA-6799581", role, f"{entity['stId']} | {entity['displayName']} | {field} count for {event['dbId']} = {occurrences}", event_url
    for obj in event["catalystActivity"]:
        url = REACTOME + str(obj["dbId"])
        cat = get(url)
        func, protein = cat["activity"], cat["physicalEntity"]
        yield str(obj["dbId"]), "activity", f"{func['databaseName']}:{func['accession']} | {func['displayName']} | {protein['stId']} {protein['displayName']}", url
    rat_url = "https://rest.uniprot.org/uniprotkb/Q7TP34.json"
    rat = get(rat_url)
    for item in rat["uniProtKBCrossReferences"]:
        if item["database"] == "InterPro" and item["id"] in {"IPR000602", "IPR029254"}:
            name = next(p["value"] for p in item["properties"] if p["key"] == "EntryName")
            yield "Q7TP34", "domain", f"InterPro:{item['id']} | {name}", rat_url
    for item in get(ENSEMBL):
        if item.get("primary_id") == "Q7TP34":
            yield "ENSRNOP00000075327", "xref", f"{item['dbname']} | {item['primary_id']} | {item['display_id']}", ENSEMBL


if __name__ == "__main__":
    with Path(__file__).with_name("records.tsv").open("w", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "field", "value", "url"))
        writer.writerows(records())
