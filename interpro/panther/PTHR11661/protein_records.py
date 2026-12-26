"""Extract UniProt features, non-GO cross-references and matching ARBA input conditions."""

import json

import requests


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response.json()


for accession in (
    "Q9Y3B7",
    "P30050",
    "P35979",
    "P23358",
    "Q9MAP3",
    "Q9SVW7",
    "P0A7J7",
    "Q586R9",
    "P0CX53",
    "P0CX54",
):
    protein = get("https://rest.uniprot.org/uniprotkb/" + accession + ".json")
    for gene in protein.get("genes", []):
        names = [gene["geneName"]["value"]] if "geneName" in gene else []
        names += [
            v["value"]
            for k in ("orderedLocusNames", "synonyms")
            for v in gene.get(k, [])
        ]
        print(
            "gene", accession, protein["organism"]["scientificName"], *names, sep="\t"
        )
    for fx in protein.get("features", []):
        if fx["type"] == "Alternative sequence":
            loc = fx["location"]
            print(
                "splice",
                accession,
                loc["start"]["value"],
                loc["end"]["value"],
                fx.get("description"),
                fx.get("featureId"),
                sep="\t",
            )
    for ref in protein.get("uniProtKBCrossReferences", []):
        if ref["database"] in (
            "RGD",
            "TAIR",
            "MGI",
            "SGD",
            "Ensembl",
            "PANTHER",
            "FunFam",
        ):
            print(
                "xref",
                accession,
                ref["database"],
                ref["id"],
                " ".join(p["value"] for p in ref.get("properties", [])),
                sep="\t",
            )
    if accession == "Q9Y3B7":
        families = {
            r["id"]
            for r in protein["uniProtKBCrossReferences"]
            if r["database"] == "FunFam"
        }
        rule = get("https://rest.uniprot.org/arba/ARBA00028608")
        for conditions in rule["mainRule"]["conditionSets"]:
            ff = [
                v["value"]
                for c in conditions["conditions"]
                if c["type"] == "FunFam id"
                for v in c["conditionValues"]
            ]
            if ff and set(ff) <= families:
                print(
                    "ARBA00028608",
                    "input",
                    json.dumps(conditions, sort_keys=True),
                    sep="\t",
                )
