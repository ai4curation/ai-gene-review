"""Verify the participation path for MRPL12 in each annotated Reactome event."""

from functools import lru_cache
import requests

# Candidate paths are checked edge by edge against the live event and complex records.
PATHS = {
    "R-HSA-5419261": [
        "R-HSA-5389843",
        "R-HSA-5368277",
        "R-HSA-5368233",
        "R-HSA-5368256",
    ],
    "R-HSA-5419264": [
        "R-HSA-9941868",
        "R-HSA-5368277",
        "R-HSA-5368233",
        "R-HSA-5368256",
    ],
    "R-HSA-5419271": [
        "R-HSA-5419280",
        "R-HSA-5368277",
        "R-HSA-5368233",
        "R-HSA-5368256",
    ],
    "R-HSA-5419273": [
        "R-HSA-5419282",
        "R-HSA-5368277",
        "R-HSA-5368233",
        "R-HSA-5368256",
    ],
    "R-HSA-5419277": [
        "R-HSA-5419275",
        "R-HSA-5368277",
        "R-HSA-5368233",
        "R-HSA-5368256",
    ],
    "R-HSA-5419281": [
        "R-HSA-5419262",
        "R-HSA-5368277",
        "R-HSA-5368233",
        "R-HSA-5368256",
    ],
    "R-HSA-9838081": ["R-HSA-9837986", "R-HSA-9837979", "R-HSA-9839674"],
    "R-HSA-9838093": ["R-HSA-9837979", "R-HSA-9839674"],
    "R-HSA-9937374": [
        "R-HSA-9937377",
        "R-HSA-9937409",
        "R-HSA-5368233",
        "R-HSA-5368256",
    ],
    "R-HSA-9937394": [
        "R-HSA-9937391",
        "R-HSA-5368277",
        "R-HSA-5368233",
        "R-HSA-5368256",
    ],
    "R-HSA-9937403": ["R-HSA-9937397", "R-HSA-5368233", "R-HSA-5368256"],
    "R-HSA-9937412": [
        "R-HSA-9937399",
        "R-HSA-5368277",
        "R-HSA-5368233",
        "R-HSA-5368256",
    ],
    "R-HSA-9937415": [
        "R-HSA-9937406",
        "R-HSA-5368277",
        "R-HSA-5368233",
        "R-HSA-5368256",
    ],
    "R-HSA-9937719": [
        "R-HSA-9937716",
        "R-HSA-5368277",
        "R-HSA-5368233",
        "R-HSA-5368256",
    ],
    "R-HSA-9937724": [
        "R-HSA-9937711",
        "R-HSA-5368277",
        "R-HSA-5368233",
        "R-HSA-5368256",
    ],
}


@lru_cache(None)
def entity(key):
    r = requests.get(
        "https://reactome.org/ContentService/data/query/" + key, timeout=40
    )
    r.raise_for_status()
    return r.json()


def children(record):
    for field in (
        "input",
        "output",
        "catalystActivity",
        "physicalEntity",
        "hasComponent",
        "hasMember",
        "hasCandidate",
        "activeUnit",
    ):
        values = record.get(field, [])
        for value in values if isinstance(values, list) else [values]:
            yield value if isinstance(value, int) else value["dbId"]


for event, intermediates in PATHS.items():
    path = [event, *intermediates]
    for parent, child in zip(path, path[1:]):
        if entity(child)["dbId"] not in children(entity(parent)):
            raise ValueError(f"Missing Reactome edge {parent} to {child}")
    ref = entity(path[-1])["referenceEntity"]
    assert ref["identifier"] == "P52815"
    print(
        event,
        entity(event)["displayName"],
        " > ".join(path),
        entity(path[-2])["displayName"],
        entity(path[-1])["displayName"],
        ref["identifier"],
        sep="\t",
    )
