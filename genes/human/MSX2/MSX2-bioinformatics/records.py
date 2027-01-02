"""Extract human MSX2 mapping, orthology, assay and interaction records."""
import csv
from pathlib import Path
from xml.etree import ElementTree

import requests


HERE = Path(__file__).resolve().parent
UNIPROT = "https://rest.uniprot.org"
ACCESSION = "P35548"


def get(url):
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response


def go_records():
    for table, keys in (("interpro2go", ("InterPro:IPR001356", "InterPro:IPR020479", "InterPro:IPR017970")),
                       ("uniprotkb_sl2go", ("UniProtKB-SubCell:SL-0191",))):
        url = f"https://current.geneontology.org/ontology/external2go/{table}"
        lines = [line for line in get(url).text.splitlines() if line.startswith(tuple(key + " " for key in keys))]
        if not lines:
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
    rule = "ARBA00028067"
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
    query = "https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/id:P35548"
    screen_ids = {"pubmed:32296183", "pubmed:32814053"}
    offset = 0
    hits = set()
    while True:
        url = f"{query}?format=tab27&firstResult={offset}&maxResults=200"
        page = get(url).text.splitlines()
        for row in csv.reader(page, delimiter="\t", quoting=csv.QUOTE_NONE):
            if len(row) <= 13 or not screen_ids.intersection(row[8].split("|")):
                continue
            if "uniprotkb:P35548" not in (row[0], row[1]):
                continue
            hits.add(" | ".join((row[0], row[1], row[6], row[8], row[13])))
        if len(page) < 200:
            break
        offset += len(page)
    for hit in sorted(hits):
        yield "IntAct", query, hit


def orthology():
    url = ("https://rest.ensembl.org/homology/id/homo_sapiens/ENSG00000120149"
           "?target_species=mus_musculus;type=orthologues;sequence=none;content-type=application/json")
    for pair in get(url).json()["data"][0]["homologies"]:
        source, target = pair["source"], pair["target"]
        yield "Ensembl Compara", url, " | ".join((source["species"], source["protein_id"],
            pair["type"], target["species"], target["protein_id"], pair["method_link_type"]))


def motif():
    for matrix_id in ("MA0708.1", "MA0188.1"):
        url = f"https://jaspar.elixir.no/api/v1/matrix/{matrix_id}/"
        record = get(url).json()
        species = ", ".join(s["name"] for s in record["species"])
        yield "JASPAR", url, " | ".join((record["matrix_id"], record["name"],
            ", ".join(record["uniprot_ids"]), record["type"], species))



def antibody_locations():
    url = "https://www.proteinatlas.org/ENSG00000120149.xml"
    gene = ElementTree.fromstring(get(url).content).find("entry")
    if gene.findtext("name") != "MSX2":
        raise ValueError("Unexpected HPA gene")
    icc = 'cellExpression[@technology="ICC/IF"]'
    overview = gene.find(icc)
    yield "HPA", url, overview.findtext("summary")
    yield "HPA", url, "ICC/IF gene-level reliability: " + overview.findtext("verification")
    for antibody in gene.findall("antibody"):
        for data in antibody.findall(f"{icc}/subAssay/data"):
            locations = [value.text for value in data.findall("location") if value.text]
            if locations:
                yield "HPA", url, " | ".join([antibody.get("id"), data.findtext("cellLine"), *locations])


if __name__ == "__main__":
    rows = [*go_records(), *matched_inputs(), *interactions(), *orthology(), *motif(), *antibody_locations()]
    with (HERE / "records.tsv").open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None)
        writer.writerow(["source", "record", "observation"])
        writer.writerows(rows)
