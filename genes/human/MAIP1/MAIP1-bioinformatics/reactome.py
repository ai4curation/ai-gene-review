"""Trace MAIP1 through human Reactome reaction participants and catalysts."""

import functools
import re
import requests

s = requests.Session()


@functools.lru_cache(None)
def get(site, k):
    r = s.get(
        "https://" + site + ".org/ContentService/data/query/" + str(k), timeout=10
    )
    r.raise_for_status()
    return r.json()


def linked(j):
    for k in [
        "input",
        "output",
        "catalystActivity",
        "physicalEntity",
        "hasComponent",
        "hasMember",
        "hasCandidate",
        "activeUnit",
    ]:
        v = j.get(k, [])
        yield from (v if isinstance(v, list) else [v])


@functools.lru_cache(None)
def search(site, dbid, ac):
    j = get(site, dbid)
    n = j["displayName"]
    v = j["schemaClass"]
    here = (j.get("stId"), n)
    if v == "EntityWithAccessionedSequence":
        if j.get("referenceEntity", {}).get("identifier") == ac:
            return [here, (ac, "UniProt")]
        return []
    for x in linked(j):
        cl = x.get("schemaClass", "")
        if cl == "EntityWithAccessionedSequence" and not re.search(
            r"\b(?:MAIP1|C2orf47)\b", x["displayName"]
        ):
            continue
        if cl not in (
            "EntityWithAccessionedSequence",
            "DefinedSet",
            "CandidateSet",
            "Complex",
            "CatalystActivity",
        ):
            continue
        result = search(site, x["dbId"], ac)
        if result:
            return [here] + result
    return []


for event in ("R-HSA-8949649", "R-HSA-8949659", "R-HSA-8949661"):
    site = "reactome"
    reaction = get(site, event)
    path = search(site, reaction["dbId"], "Q8WWC4")
    if not path:
        raise ValueError(f"MAIP1 absent from {event}")
    trail = " > ".join(" ".join(filter(None, pair)) for pair in path)
    print(event, trail, sep="\t")
