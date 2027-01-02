"""Verify one Reactome participant path per MRPL51 annotation against the Content Service."""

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
    "R-HSA-5419261 R-HSA-5389843 R-HSA-5368277 R-HSA-5368233 R-HSA-5368168",
    "R-HSA-5419264 R-HSA-9941868 R-HSA-5368277 R-HSA-5368233 R-HSA-5368168",
    "R-HSA-5419271 R-HSA-5419280 R-HSA-5368277 R-HSA-5368233 R-HSA-5368168",
    "R-HSA-5419273 R-HSA-5368233 R-HSA-5368168",
    "R-HSA-5419277 R-HSA-5419275 R-HSA-5368277 R-HSA-5368233 R-HSA-5368168",
    "R-HSA-5419281 R-HSA-5419262 R-HSA-5368277 R-HSA-5368233 R-HSA-5368168",
    "R-HSA-9937374 R-HSA-5368233 R-HSA-5368168",
    "R-HSA-9937394 R-HSA-9937391 R-HSA-5368277 R-HSA-5368233 R-HSA-5368168",
    "R-HSA-9937403 R-HSA-9937397 R-HSA-5368233 R-HSA-5368168",
    "R-HSA-9937412 R-HSA-9937397 R-HSA-5368233 R-HSA-5368168",
    "R-HSA-9937415 R-HSA-9937406 R-HSA-5368277 R-HSA-5368233 R-HSA-5368168",
    "R-HSA-9937719 R-HSA-9937716 R-HSA-5368277 R-HSA-5368233 R-HSA-5368168",
    "R-HSA-9937724 R-HSA-9937711 R-HSA-5368277 R-HSA-5368233 R-HSA-5368168",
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


for path in PATHS:
    entities = [record(identifier) for identifier in path.split()]
    for parent, child in zip(entities, entities[1:]):
        assert child["dbId"] in children(parent), (
            parent["displayName"],
            child["displayName"],
        )
    subunit, member = entities[-2:]
    acc = member["referenceEntity"]["identifier"]
    assert acc == "Q4U2R6"
    print(
        entities[0]["stId"],
        entities[0]["displayName"],
        path,
        subunit["displayName"],
        member["displayName"],
        acc,
        sep="\t",
    )
