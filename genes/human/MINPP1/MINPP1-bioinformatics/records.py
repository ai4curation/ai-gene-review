"""Extract MINPP1 enzyme and location mappings, orthology, and assay records."""
import csv
from pathlib import Path

import requests
from bs4 import BeautifulSoup


HERE = Path(__file__).resolve().parent
UNIPROT = "https://rest.uniprot.org"
ACCESSION = "Q9UNW1"


def get(url):
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response


def go_records():
    sources = {
        "rhea2go": ["RHEA:20960", "RHEA:16989", "RHEA:77143", "RHEA:77147", "RHEA:27381"],
        "ec2go": ["EC:3.1.3.80"],
        "interpro2go": ["InterPro:IPR016274"],
        "uniprotkb_sl2go": ["UniProtKB-SubCell:SL-0096", "UniProtKB-SubCell:SL-0039", "UniProtKB-SubCell:SL-0243"],
    }
    for table, keys in sources.items():
        url = f"https://current.geneontology.org/ontology/external2go/{table}"
        lines = [line for line in get(url).text.splitlines() if line.startswith(tuple(key + " " for key in keys))]
        if {line.split()[0] for line in lines} != set(keys):
            raise ValueError(f"Missing mappings in {table}")
        for line in lines:
            yield table, url, line


def matched_inputs():
    protein = get(f"{UNIPROT}/uniprotkb/{ACCESSION}.json").json()
    inputs = {
        f"{db} id": {x["id"] for x in protein["uniProtKBCrossReferences"] if x["database"] == db}
        for db in ("PANTHER", "FunFam", "InterPro")
    }
    inputs["taxon"] = {*protein["organism"]["lineage"], protein["organism"]["scientificName"]}
    rule = "ARBA00027168"
    url = f"{UNIPROT}/arba/{rule}.json"
    found = False
    for idx, group in enumerate(get(url).json()["mainRule"]["conditionSets"], 1):
        matches = []
        for condition in group["conditions"]:
            if condition["isNegative"]:
                raise ValueError(f"Recheck the negative condition in {rule}")
            kind = condition["type"]
            hits = inputs[kind] & {x["value"] for x in condition["conditionValues"]}
            if not hits:
                break
            matches.append(kind + "=" + "|".join(sorted(hits)))
        else:
            found = True
            yield rule, url, f"{ACCESSION} matches group {idx}: " + " AND ".join(matches)
    if not found:
        raise ValueError(f"No match for {rule}; inspect updated input records")


def interactions():
    query = "https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/id:Q9UNW1"
    screen_ids = {"pubmed:32296183"}
    offset = 0
    hits = set()
    while True:
        url = f"{query}?format=tab27&firstResult={offset}&maxResults=200"
        page = get(url).text.splitlines()
        for row in csv.reader(page, delimiter="\t", quoting=csv.QUOTE_NONE):
            if len(row) <= 13 or not screen_ids.intersection(row[8].split("|")):
                continue
            if "uniprotkb:Q9UNW1" not in (row[0], row[1]):
                continue
            hits.add(" | ".join((row[0], row[1], row[6], row[8], row[13])))
        if len(page) < 200:
            break
        offset += len(page)
    for hit in sorted(hits):
        yield "IntAct", query, hit


def orthology():
    url = ("https://rest.ensembl.org/homology/id/homo_sapiens/ENSG00000107789"
           "?target_species=mus_musculus;type=orthologues;sequence=none;content-type=application/json")
    for pair in get(url).json()["data"][0]["homologies"]:
        source, target = pair["source"], pair["target"]
        yield "Ensembl Compara", url, " | ".join((source["species"], source["protein_id"],
            pair["type"], target["species"], target["protein_id"], pair["method_link_type"]))


def caffrey_assay():
    url = "https://www.brenda-enzymes.org/literature.php?e=3.1.3.62&r=646438"
    document = BeautifulSoup(get(url).content, "html.parser")
    for row in document.select("tr"):
        cells = [" ".join(cell.stripped_strings) for cell in row.find_all("td", recursive=False)]
        if "Homo sapiens" not in cells:
            continue
        if any("D-myo-inositol 1,4,5-trisphosphate + phosphate" in cell or
               "MIPP cDNA from Jurkat T-cells" in cell for cell in cells):
            yield "BRENDA (PMID:9923613)", url, " | ".join(cell for cell in cells if cell not in {"", "-", "?"})


if __name__ == "__main__":
    rows = [*go_records(), *matched_inputs(), *interactions(), *orthology(), *caffrey_assay()]
    with (HERE / "records.tsv").open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None)
        writer.writerow(["source", "record", "observation"])
        writer.writerows(rows)
