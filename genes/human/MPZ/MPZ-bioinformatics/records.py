"""Retrieve the mapping evidence and Reactome product for the human MPZ review."""
import csv
from io import BytesIO
from pathlib import Path

import requests
from openpyxl import load_workbook


def get(url, **params):
    response = requests.get(url, params=params, timeout=60)
    response.raise_for_status()
    return response


def mappings():
    external = "https://current.geneontology.org/ontology/external2go"
    for name, identifiers in [
        ("interpro2go", ("InterPro:IPR000920",)),
        ("uniprotkb_sl2go", ("UniProtKB-SubCell:SL-0039", "UniProtKB-SubCell:SL-0176")),
    ]:
        url = f"{external}/{name}"
        lines = get(url).text.splitlines()
        for identifier in identifiers:
            rows = [line for line in lines if line.startswith(identifier + " ")]
            if not rows:
                raise ValueError(f"{identifier} is missing from {name}")
            for line in rows:
                yield name, identifier, line, url

    source, target = "GO:0007268", "GO:0045202"
    url = f"https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/{source}/paths/{target}"
    response = get(url, relations="is_a,part_of,occurs_in")
    paths = response.json()["results"]
    if not paths:
        raise ValueError(f"No ontology path from {source} to {target}")
    for path in paths:
        statement = " | ".join(f"{edge['child']} {edge['relationship']} {edge['parent']}" for edge in path)
        yield "QuickGO ontology path", source, statement, response.url

    base = "https://reactome.org/ContentService/data/query"
    event_url = f"{base}/R-HSA-9614787"
    event = get(event_url).json()
    for output in event["output"]:
        product = get(f"{base}/{output['stId']}").json()
        if product["referenceEntity"].get("identifier") == "P25189":
            parts = [event["displayName"], product["stIdVersion"], product["displayName"],
                     product["speciesName"], product["referenceEntity"]["identifier"]]
            yield "Reactome output", event["stIdVersion"], " | ".join(parts), event_url
            return
    raise ValueError("MPZ missing from the expression event's products")


def structure():
    base = "https://www.ebi.ac.uk/pdbe/api/pdb/entry"
    url = f"{base}/molecules/8iia"
    summary = get(f"{base}/summary/8iia").json()["8iia"][0]
    for entity in get(url).json()["8iia"]:
        for source in entity.get("source") or []:
            if source["tax_id"] == 9606 and "Myelin protein P0" in entity["molecule_name"]:
                parts = [summary["title"], source["organism_scientific_name"],
                         "expression host " + source["expression_host_scientific_name"],
                         "chain " + ",".join(entity["in_chains"])]
                return "PDBe", "8IIA", " | ".join(parts), url
    raise ValueError("Human MPZ entity missing from 8IIA")


def zebrafish():
    url = "https://api.figshare.com/v2/articles/14386115/versions/1"
    item, = get(url).json()["files"]
    book = load_workbook(BytesIO(get(item["download_url"]).content), read_only=True)
    sheet = book["3_FASP MSe (562)"]
    for number, row in enumerate(sheet.values, start=1):
        if row[0] == "A0A2R8QN30":
            fields = [sheet.title, f"row {number}", *row[:4]]
            return "PMID:33898427 Table S1", row[0], " | ".join(fields), url
    raise ValueError("Zebrafish SF7 accession missing from the published myelin proteome")


def reciprocal_screen():
    url = "https://s3.amazonaws.com/pmc-oa-opendata/PMC7440162.1/mmc4.xlsx"
    book = load_workbook(BytesIO(get(url).content), read_only=True, data_only=True)
    rows = iter(book.active.values)
    headers = next(rows)
    for number, values in enumerate(rows, start=2):
        record = dict(zip(headers, values))
        prey, bait = record["Prey_Gene_Name"], record["Bait_Gene_Name"]
        if {prey, bait} == {"MPZ", "IL6R"}:
            statement = f"row {number} | prey {prey} | bait {bait} | reciprocal {record['Binding_BothOrientations']}"
            yield "PMID:32822567 Data S4", f"{prey}-{bait}", statement, url


if __name__ == "__main__":
    rows = [*mappings(), structure(), zebrafish(), *reciprocal_screen()]
    with Path(__file__).with_name("records.tsv").open("w", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "record", "evidence", "url"))
        writer.writerows(rows)
