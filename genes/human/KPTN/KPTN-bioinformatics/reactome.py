"""Trace KPTN through human Reactome reaction participants and catalysts."""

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
        if isinstance(x, int):
            x = get(site, x)
        if not isinstance(x, dict):
            continue
        cl = x.get("schemaClass", "")
        if cl == "EntityWithAccessionedSequence" and not re.search(
            r"\b(?:KPTN|Kaptin)\b", x["displayName"]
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


for event in ("R-HSA-9639287", "R-HSA-9640237", "R-HSA-9640254", "R-HSA-9657619"):
    site = "reactome"
    reaction = get(site, event)
    path = search(site, reaction["dbId"], "Q9Y664")
    if not path:
        raise ValueError(f"KPTN absent from {event}")
    trail = " > ".join(" ".join(filter(None, pair)) for pair in path)
    print(event, trail, sep="\t")
