"""Identify cytosolic PEBP1 among the input participants of the RAF1 binding event."""

import requests


def record(stable):
    response = requests.get(
        "https://reactome.org/ContentService/data/query/" + stable, timeout=45
    )
    response.raise_for_status()
    return response.json()


event = record("R-HSA-5675417")
for participant in event["input"]:
    entity = record(participant["stId"])
    ref = entity.get("referenceEntity", {})
    if ref.get("identifier") == "P30086":
        print(
            event["stId"],
            event["displayName"],
            entity["stId"],
            entity["displayName"],
            ref["identifier"],
            sep="\t",
        )
        break
else:
    raise ValueError("No P30086 input found")
