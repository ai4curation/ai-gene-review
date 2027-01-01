"""Retrieve the source records behind the human MAN2C1 annotation review."""
import csv
from pathlib import Path

import requests
from bs4 import BeautifulSoup


def get(url, **params):
    result = requests.get(url, params=params, timeout=60)
    result.raise_for_status()
    return result


def mapping_lines():
    tables = {
        "interpro2go": ["InterPro:" + key for key in
                        ("IPR000602", "IPR011682", "IPR015341", "IPR037094", "IPR011013", "IPR011330")],
        "ec2go": ["EC:3.2.1.24"],
        "uniprotkb_sl2go": ["UniProtKB-SubCell:SL-0086"],
    }
    for table, keys in tables.items():
        url = "https://current.geneontology.org/ontology/external2go/" + table
        lines = get(url).text.splitlines()
        for key in keys:
            hits = [line for line in lines if line.startswith(key + " ")]
            if not hits:
                raise ValueError(f"Missing mapping for {key}")
            for line in hits:
                yield table, key, line, url


def rule_inputs():
    url = "https://rest.uniprot.org/arba/ARBA00027805.json"
    human = get("https://rest.uniprot.org/uniprotkb/Q9NTJ4.json").json()
    taxon = get("https://rest.uniprot.org/taxonomy/9606.json").json()
    interpro = {x["id"] for x in human["uniProtKBCrossReferences"] if x["database"] == "InterPro"}
    names = {x["scientificName"] for x in taxon["lineage"]}
    for group in get(url).json()["mainRule"]["conditionSets"]:
        inputs = []
        for cond in group["conditions"]:
            values = [x["value"] for x in cond["conditionValues"]]
            allowed = interpro if cond["type"] == "InterPro id" else names if cond["type"] == "taxon" else set()
            if cond["isNegative"] or not allowed.intersection(values):
                break
            inputs.append(cond["type"] + " " + "/".join(values))
        else:
            yield "ARBA matched inputs", "ARBA00027805", "Q9NTJ4 | " + " AND ".join(inputs), url


def catalyst():
    base = "https://reactome.org/ContentService/data/query/"
    event = get(base + "R-HSA-6799545").json()
    activity, = event["catalystActivity"]
    complex_id = get(base + str(activity["dbId"])).json()["physicalEntity"]["stId"]
    complex_record = get(base + complex_id).json()
    for component in complex_record["hasComponent"]:
        if component["schemaClass"] == "EntityWithAccessionedSequence":
            protein = get(base + component["stId"]).json()
            if protein["referenceEntity"]["identifier"] == "Q9NTJ4":
                yield "Reactome catalyst", event["stId"], " | ".join([
                    event["stIdVersion"], event["displayName"], complex_record["displayName"],
                    protein["displayName"], "UniProtKB:Q9NTJ4",
                ]), base + event["stId"]
                return
    raise ValueError("Missing human MAN2C1 component in Reactome catalyst")


def loci():
    for accession in ("Q97UK5", "B5YNY8"):
        url = f"https://rest.uniprot.org/uniprotkb/{accession}.json"
        entry = get(url).json()
        names = [v["value"] for gene in entry.get("genes", []) for key in
                 ("orderedLocusNames", "orfNames") for v in gene.get(key, [])]
        if not names:
            raise ValueError(f"No locus for {accession}")
        yield "UniProt locus", accession, " | ".join([
            accession, entry["organism"]["scientificName"], *names,
        ]), url


def archaeal_assay():
    url = "https://www.cazy.org/GH38_characterized.html"
    html = BeautifulSoup(get(url).content, "html.parser")
    for row in html.select("tr"):
        cells = row.find_all("td", recursive=False)
        if len(cells) < 6 or cells[5].get_text(strip=True) != "Q97UK5":
            continue
        article = cells[2].find("a", href=True)["href"].rstrip("/").split("/")[-1]
        fields = [cells[i].get_text(" ", strip=True) for i in (0, 1, 3, 5)]
        yield "CAZy characterized GH38", "Q97UK5", " | ".join([*fields, "PMID:" + article]), url
        return
    raise ValueError("The characterized GH38 table lacks Q97UK5")


if __name__ == "__main__":
    rows = [*mapping_lines(), *rule_inputs(), *catalyst(), *loci(), *archaeal_assay()]
    with Path(__file__).with_name("records.tsv").open("w", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "record", "evidence", "url"))
        writer.writerows(rows)
