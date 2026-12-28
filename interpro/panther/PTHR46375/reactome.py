"""Trace both human adaptors through human Reactome reaction participants and catalysts."""

import csv
from pathlib import Path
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
            r"\b(?:KBTBD13|KLHL42|KLHDC5|Ctb9)\b", x["displayName"]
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


for symbol, accession in (("KBTBD13", "C9JR72"), ("KLHL42", "Q9P2K6")):
    folder = Path("genes/human") / symbol
    with (folder / f"{symbol}-goa.tsv").open() as handle:
        events = {row["REFERENCE"].removeprefix("Reactome:") for row in csv.DictReader(handle, delimiter="\t")
                  if row["REFERENCE"].startswith("Reactome:")}
    with (folder / f"{symbol}-reactome-records.tsv").open("w") as out:
        print("# Reactome human event participant paths.", file=out)
        print("event", "accession", "participant path", sep="\t", file=out)
        for event in sorted(events):
            reaction = get("reactome", event)
            path = search("reactome", reaction["dbId"], accession)
            if not path:
                raise ValueError(f"{symbol} absent from {event}")
            trail = " > ".join(" ".join(filter(None, pair)) for pair in path)
            print(event, accession, trail, sep="\t", file=out)
