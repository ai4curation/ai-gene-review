"""Reproduce the database records used alongside the MIEF2 primary literature."""
import csv

from bs4 import BeautifulSoup
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


TARGET = "Q96C03"
DIRECTORY = Path(__file__).resolve().parent
SESSION = requests.Session()
SESSION.mount("https://", HTTPAdapter(max_retries=Retry(
    total=3, backoff_factor=1, status_forcelist=(429, 500, 502, 503, 504))))
UNIPROT = "https://rest.uniprot.org"
INTACT = "https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/"


def get(url, **params):
    response = SESSION.get(url, params=params, timeout=60)
    response.raise_for_status()
    return response


def mappings():
    url = "https://current.geneontology.org/ontology/external2go/interpro2go"
    for line in get(url).text.splitlines():
        if line.startswith("InterPro:IPR045909 "):
            yield "InterPro2GO", url, line
    url = "https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR045909"
    entry = get(url).json()["metadata"]
    for paragraph in entry["description"]:
        for text in BeautifulSoup(paragraph["text"], "html.parser").find_all("p"):
            yield "InterPro description", url, " ".join(text.stripped_strings)
    url = UNIPROT + "/locations/SL-0172"
    location = get(url).json()
    for term in location["geneOntologies"]:
        yield "UniProt location", url, f"{location['id']} {location['name']} > {term['goId']} {term['name']}"
    target = get(UNIPROT + "/uniprotkb/" + TARGET + ".json").json()
    inputs = {"FunFam id": {ref["id"] for ref in target["uniProtKBCrossReferences"]
                            if ref["database"] == "FunFam"},
              "taxon": set(target["organism"]["lineage"] + [target["organism"]["scientificName"]])}
    url = UNIPROT + "/arba/ARBA00087305"
    for index, group in enumerate(get(url).json()["mainRule"]["conditionSets"], 1):
        matches = []
        for c in group["conditions"]:
            if c["isNegative"]:
                raise ValueError("ARBA acquired a negative condition. Inspect the rule.")
            values = {v["value"] for v in c["conditionValues"]}
            found = values & inputs[c["type"]]
            if not found:
                break
            matches.append(c["type"] + "=" + "|".join(sorted(found)))
        else:
            yield "ARBA inputs", url, f"Q96C03 matches group {index}: " + " AND ".join(matches)


def interactions():
    url = INTACT + "id:" + TARGET
    partners = {"Q9UI14", "Q9UMX0", "Q9UMX0-2", "Q6RW13", "O00429"}
    text = get(url, format="tab25", firstResult=0, maxResults=500).text
    for row in csv.reader(text.splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE):
        proteins = {r.removeprefix("uniprotkb:") for r in row[:2]}
        if TARGET in proteins and proteins & partners:
            record = " | ".join(row[i] for i in (0, 1, 6, 8, 9, 10, 11, 13))
            yield "IntAct", url, record


if __name__ == "__main__":
    with (DIRECTORY / "records.tsv").open("w") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None)
        writer.writerow(("source", "query", "record"))
        writer.writerows(sorted(set(mappings()) | set(interactions())))
