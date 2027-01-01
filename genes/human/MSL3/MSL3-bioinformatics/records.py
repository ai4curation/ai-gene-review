"""Extract human MSL3 source mappings, interaction, complex and structure records."""
import csv
from pathlib import Path
from xml.etree import ElementTree

import requests


HERE = Path(__file__).resolve().parent
UNIPROT = "https://rest.uniprot.org"
ACCESSION = "Q8N5Y2"


def get(url):
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response


def go_records():
    for table, key in (("interpro2go", "InterPro:IPR008676"), ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0191")):
        url = f"https://current.geneontology.org/ontology/external2go/{table}"
        lines = [line for line in get(url).text.splitlines() if line.startswith(key + " ")]
        if not lines:
            raise ValueError(f"Missing {key} in {table}")
        for line in lines:
            yield table, url, line


def matched_inputs():
    protein = get(f"{UNIPROT}/uniprotkb/{ACCESSION}.json").json()
    inputs = {
        f"{db} id": {x["id"] for x in protein["uniProtKBCrossReferences"] if x["database"] == db}
        for db in ("PANTHER", "FunFam", "InterPro")
    }
    inputs["taxon"] = {*protein["organism"]["lineage"], protein["organism"]["scientificName"]}
    for rule in ("ARBA00029082", "ARBA00090469"):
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


def interaction():
    base = "https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/"
    url = base + "id:Q8N5Y2%20AND%20id:O76024?format=tab27"
    hits = []
    for line in get(url).text.splitlines():
        row = line.split("\t")
        if len(row) > 13 and {row[0], row[1]} == {"uniprotkb:Q8N5Y2", "uniprotkb:O76024"} and "pubmed:32814053" in row[8].split("|"):
            hits.append(" | ".join([row[0], row[1], row[6], row[8], row[13]]))
    if not hits:
        raise ValueError("No MSL3–WFS1 pair for PMID:32814053")
    for hit in sorted(set(hits)):
        yield "IntAct", url, hit


def complex_and_reaction():
    url = "https://www.ebi.ac.uk/intact/complex-ws/complex/CPX-815"
    entry = get(url).json()
    p = next(p for p in entry["participants"] if p["identifier"] == ACCESSION)
    yield "Complex Portal", url, " | ".join([entry["name"], entry["systematicName"], p["identifier"], p["name"]])
    url = "https://reactome.org/ContentService/data/query/R-HSA-3321883"
    event = get(url).json()
    for compartment in event["compartment"]:
        yield "Reactome", url, " | ".join([event["displayName"], compartment["displayName"]])


def antibody_locations():
    url = "https://www.proteinatlas.org/ENSG00000005302.xml"
    gene = ElementTree.fromstring(get(url).content).find("entry")
    if gene.findtext("name") != "MSL3":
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


def structure():
    url = "https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/3oa6"
    for entry in get(url).json()["3oa6"]:
        if entry["molecule_type"] not in ("polypeptide(L)", "polydeoxyribonucleotide"):
            continue
        species = ", ".join(sorted({s["organism_scientific_name"] for s in entry.get("source", [])}))
        yield "PDB 3OA6", url, " | ".join([
            "chains " + ",".join(entry["in_chains"]), entry["molecule_name"][0], species, entry["sample_preparation"],
        ])


if __name__ == "__main__":
    rows = [*go_records(), *matched_inputs(), *interaction(), *complex_and_reaction(), *antibody_locations(), *structure()]
    with (HERE / "records.tsv").open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None)
        writer.writerow(["source", "record", "observation"])
        writer.writerows(rows)
