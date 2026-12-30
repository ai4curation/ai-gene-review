"""Verify one Reactome participant path for human MRPL11 and RPL12 against the Content Service."""

from functools import lru_cache

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

session = requests.Session()
session.mount(
    "https://",
    HTTPAdapter(
        max_retries=Retry(
            total=5, backoff_factor=2, status_forcelist=(429, 502, 503, 504)
        )
    ),
)

PATHS = (
    ("Q9Y3B7", "R-HSA-5419261 R-HSA-5389843 R-HSA-5368277 R-HSA-5368233 R-HSA-5368251"),
    ("Q9Y3B7", "R-HSA-5419264 R-HSA-9941868 R-HSA-5368277 R-HSA-5368233 R-HSA-5368251"),
    ("Q9Y3B7", "R-HSA-5419271 R-HSA-5419280 R-HSA-5368277 R-HSA-5368233 R-HSA-5368251"),
    ("Q9Y3B7", "R-HSA-5419273 R-HSA-5419282 R-HSA-5368277 R-HSA-5368233 R-HSA-5368251"),
    ("Q9Y3B7", "R-HSA-5419277 R-HSA-5419275 R-HSA-5368277 R-HSA-5368233 R-HSA-5368251"),
    ("Q9Y3B7", "R-HSA-5419281 R-HSA-5419262 R-HSA-5368277 R-HSA-5368233 R-HSA-5368251"),
    ("Q9Y3B7", "R-HSA-9937374 R-HSA-9937377 R-HSA-9937409 R-HSA-5368233 R-HSA-5368251"),
    ("Q9Y3B7", "R-HSA-9937394 R-HSA-9937391 R-HSA-5368277 R-HSA-5368233 R-HSA-5368251"),
    ("Q9Y3B7", "R-HSA-9937403 R-HSA-9937397 R-HSA-5368233 R-HSA-5368251"),
    ("Q9Y3B7", "R-HSA-9937412 R-HSA-9937399 R-HSA-5368277 R-HSA-5368233 R-HSA-5368251"),
    ("Q9Y3B7", "R-HSA-9937415 R-HSA-9937406 R-HSA-5368277 R-HSA-5368233 R-HSA-5368251"),
    ("Q9Y3B7", "R-HSA-9937719 R-HSA-9937716 R-HSA-5368277 R-HSA-5368233 R-HSA-5368251"),
    ("Q9Y3B7", "R-HSA-9937724 R-HSA-9937711 R-HSA-5368277 R-HSA-5368233 R-HSA-5368251"),
    ("P30050", "R-HSA-156826 R-HSA-72499 R-HSA-72408"),
)


@lru_cache(None)
def record(identifier):
    url = "https://reactome.org/ContentService/data/query/" + identifier
    response = session.get(url, timeout=45)
    response.raise_for_status()
    return response.json()


def children(entity):
    for field in (
        "input",
        "output",
        "physicalEntity",
        "catalystActivity",
        "hasComponent",
        "hasMember",
        "hasCandidate",
        "activeUnit",
        "regulatedBy",
        "regulator",
    ):
        values = entity.get(field, [])
        for child in values if isinstance(values, list) else [values]:
            yield child["dbId"]


for accession, path in PATHS:
    entities = [record(identifier) for identifier in path.split()]
    for parent, child in zip(entities, entities[1:]):
        assert child["dbId"] in children(parent), (
            parent["displayName"],
            child["displayName"],
        )
    subunit, member = entities[-2:]
    acc = member["referenceEntity"]["identifier"]
    assert acc == accession
    print(
        entities[0]["stId"],
        entities[0]["displayName"],
        path,
        subunit["displayName"],
        member["displayName"],
        acc,
        sep="\t",
    )

# Some older event identifiers have been withdrawn. Preserve the HTTP result.
EVENTS = (
    "R-HSA-1799332",
    "R-HSA-1799335",
    "R-HSA-192704",
    "R-HSA-192841",
    "R-HSA-6791218",
    "R-HSA-72671",
    "R-HSA-72672",
    "R-HSA-72673",
    "R-HSA-927789",
    "R-HSA-927813",
    "R-HSA-927832",
    "R-HSA-927836",
    "R-HSA-927889",
    "R-HSA-9948291",
    "R-HSA-9948300",
    "R-HSA-9948301",
    "R-HSA-9948317",
    "R-HSA-9948318",
    "R-HSA-9948360",
    "R-HSA-9948362",
    "R-HSA-9948427",
    "R-HSA-9948458",
    "R-HSA-9954723",
    "R-HSA-9954727",
    "R-HSA-9954730",
    "R-HSA-9954919",
    "R-HSA-9955731",
)

for identifier in EVENTS:
    root = "https://reactome.org/ContentService/data/"
    event = session.get(root + "query/" + identifier, timeout=45)
    if event.status_code == 404:
        print(identifier, "event unavailable (HTTP 404)", sep="\t")
        continue
    event.raise_for_status()
    response = session.get(root + "participants/" + identifier, timeout=45)
    response.raise_for_status()
    matches = [
        e
        for e in response.json()
        if any(ref.get("identifier") == "P30050" for ref in e.get("refEntities", []))
    ]
    assert matches, identifier
    for entity in matches:
        print(
            identifier,
            event.json()["displayName"],
            entity["displayName"],
            "P30050",
            sep="\t",
        )
