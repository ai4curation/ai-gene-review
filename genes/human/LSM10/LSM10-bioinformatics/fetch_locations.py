"""Fetch Atlas localization calls and verify a Reactome participant path through each GOA event."""
import argparse
import csv
from functools import cache
import sys

import requests
import yaml

REACTOME = "https://reactome.org/ContentService/data/query/"


def fetch_json(url):
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response.json()


def location_records(ensembl, accession, goa, path):
    atlas_url = f"https://www.proteinatlas.org/{ensembl}.json"
    atlas = fetch_json(atlas_url)
    if atlas["Ensembl"] != ensembl:
        raise ValueError(f"Unexpected Atlas record for {ensembl}")
    calls = [{"gene_id": ensembl, "field": field, "value": value, "Reliability (IF)": atlas["Reliability (IF)"]}
             for field in ("Subcellular main location", "Subcellular additional location")
             for value in (atlas.get(field) or [])]

    @cache
    def record(identifier):
        return fetch_json(REACTOME + identifier)

    def links(identifier, field):
        return {child["stId"] for child in record(identifier).get(field, []) if child.get("stId")}

    for parent, child in zip(path, path[1:]):
        if child not in links(parent, "hasComponent"):
            raise ValueError(f"{child} is absent from {parent}")
    entity = record(path[-1])
    if entity["referenceEntity"]["identifier"] != accession:
        raise ValueError(f'{entity["stId"]} does not represent {accession}')
    compartment, = entity["compartment"]
    term = "GO:" + compartment["accession"]
    with open(goa) as stream:
        events = sorted({row["REFERENCE"].removeprefix("Reactome:") for row in csv.DictReader(stream, delimiter="\t")
                         if row["GENE PRODUCT ID"] == accession and row["REFERENCE"].startswith("Reactome:")
                         and row["GO TERM"] == term})
    routes = []
    for event in events:
        sides = [side for side in ("input", "output") if path[0] in links(event, side)]
        if not sides:
            raise ValueError(f"{path[0]} is absent from both sides of {event}")
        routes.extend(dict(event=event, side=side, entity_path=list(path)) for side in sides)
    return {"human_protein_atlas": dict(source_url=atlas_url, location_calls=calls),
            "reactome": dict(entities=[dict(stId=entity["stId"], displayName=entity["displayName"],
                                            compartment=compartment["displayName"], go_id=term,
                                            source_url=REACTOME + path[-1])],
                             reaction_paths=routes, source_records=[REACTOME + i for i in sorted(set(events + path))])}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ensembl")
    parser.add_argument("accession")
    parser.add_argument("goa")
    parser.add_argument("path", nargs="+", help="Reactome complex, component(s), and final protein entity")
    args = parser.parse_args()
    yaml.safe_dump(location_records(args.ensembl, args.accession, args.goa, args.path), sys.stdout, sort_keys=False)
