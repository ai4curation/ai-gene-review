"""Check the two gene reviews' database and supplementary records against their sources."""

import argparse
from functools import lru_cache
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import requests
import yaml


HUMAN = Path(__file__).resolve().parents[2]
SESSION = requests.Session()


def check(actual, expected, locator):
    if actual != expected:
        raise ValueError(f"{locator}: expected {expected!r}; found {actual!r}")


@lru_cache
def entity(identifier):
    url = "https://reactome.org/ContentService/data/query/" + identifier
    response = SESSION.get(url, timeout=30)
    response.raise_for_status()
    return response.json()


def check_reactome(row):
    parent = row["event"]
    check(row["relationships"][0], row["direction"], parent)
    for edge, child in zip(row["relationships"], row["participant_path"], strict=True):
        values = entity(parent)[edge]
        if isinstance(values, dict):
            values = [values]
        identifiers = {str(v.get("stId") or v["dbId"]) if isinstance(v, dict) else str(v) for v in values}
        if child not in identifiers:
            raise ValueError(f"{parent} no longer has {child} via {edge}")
        parent = child
    check(parent, row["entity"], row["event"])
    terminal = entity(parent)
    check(terminal["displayName"], row["display_name"], parent)
    check(terminal["referenceEntity"]["identifier"], row["accession"], parent)


@lru_cache
def download(url):
    response = SESSION.get(url, timeout=60)
    response.raise_for_status()
    return response.content


def worksheet_rows(url, worksheet, numbers):
    with ZipFile(BytesIO(download(url))) as book:
        strings = ["".join(item.itertext()) for item in ET.fromstring(book.read("xl/sharedStrings.xml"))]
        rows = {}
        with book.open(f"xl/worksheets/{worksheet}.xml") as stream:
            for _, element in ET.iterparse(stream, events=["end"]):
                if element.tag.rsplit("}", 1)[-1] != "row":
                    continue
                number = int(element.attrib["r"])
                if number in numbers:
                    row = {}
                    for cell in element:
                        value = cell.findtext("{*}v")
                        if value is not None:
                            col = cell.attrib["r"].removesuffix(str(number))
                            row[col] = strings[int(value)] if cell.get("t") == "s" else value
                    rows[number] = row
                element.clear()
                if number >= max(numbers):
                    break
        return rows


def check_source(row):
    source = row["source"]
    if source == "Reactome":
        check_reactome(row)
    elif source == "MitoCoP Table S1":
        number = row["row"]
        rows = worksheet_rows(row["source_url"], row["worksheet"], {2, number})
        for col in ("A", "C", "D", "E", "Q"):
            check(rows[number][col], str(row[rows[2][col]]), f"Table S1 {col}{number}")
    elif source == "Sarraf et al. interaction workbook":
        number = int(row["cell"][1:])
        rows = worksheet_rows(row["source_url"], row["worksheet"], {number})
        check(rows[number]["A"], row["gene_symbol"], row["cell"])
    elif source == "Human Protein Atlas":
        response = SESSION.get(f"https://www.proteinatlas.org/{row['ensembl']}.json", timeout=30)
        response.raise_for_status()
        record = response.json()
        check(record["Ensembl"], row["ensembl"], source)
        check(record["Reliability (IF)"], row["gene_level_IF_reliability"], source)
        if row["location"] not in record[row["field"]]:
            raise ValueError(f"Missing HPA location {row['location']}")
    elif source == "QuickGO":
        response = SESSION.get("https://www.ebi.ac.uk/QuickGO/services/annotation/search",
                               params={"geneProductId": row["gene_product"], "goId": row["go_id"],
                                       "goUsage": "exact", "reference": row["reference"], "limit": 100},
                               headers={"Accept": "application/json"}, timeout=30)
        response.raise_for_status()
        result = response.json()
        if not any(item["geneProductId"] == row["gene_product"] and item["goId"] == row["go_id"]
                   and item["goEvidence"] == row["evidence"] and item["reference"] == row["reference"]
                   for item in result["results"]):
            raise ValueError(f"No matching QuickGO donor annotation: {row}")
    else:
        raise ValueError(f"Unknown source {source}")


def check_intact(records):
    accession = records["query_accession"]
    expected = {row["interaction_id"]: row for row in records["records"]}
    page = 0
    while expected:
        response = SESSION.post(records["source_url"],
                                params={"query": accession, "page": page, "pageSize": 200, "draw": 1}, timeout=60)
        response.raise_for_status()
        result = response.json()
        for item in result["data"]:
            row = expected.pop(item["ac"], None)
            if row is None:
                continue
            a, b = item["uniqueIdA"], item["uniqueIdB"]
            partner = b if a.partition("-")[0] == accession else a
            if accession not in {a.partition("-")[0], b.partition("-")[0]} or row["go_partner"] not in {partner, partner.partition("-")[0]}:
                raise ValueError(f"Unexpected participant pair in {item['ac']}")
            actual = (a, b, item["detectionMethod"], item["expansionMethod"] or "none",
                      "PMID:" + str(item["publicationPubmedIdentifier"]), item["negative"])
            want = (row["participant_a"], row["participant_b"], row["assay"], row["complex_expansion"], row["publication"], False)
            check(actual, want, item["ac"])
        page += 1
        if page * 200 >= result["recordsFiltered"] or not result["data"]:
            break
    if expected:
        raise ValueError(f"Missing IntAct records for {accession}: {sorted(expected)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("genes", nargs="+", choices=["MTERF3", "MTERF4"])
    for gene in parser.parse_args().genes:
        folder = HUMAN / gene
        sources = yaml.safe_load((folder / f"{gene}-source-records.yaml").read_text())["records"]
        for source_row in sources:
            check_source(source_row)
        interactions = yaml.safe_load((folder / f"{gene}-intact-records.yaml").read_text())
        check_intact(interactions)
        print(f"{gene}: checked {len(sources)} source records and {len(interactions['records'])} IntAct records")
