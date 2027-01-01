"""Retrieve the source records behind the human MAN2A2 annotation review."""
import csv
from pathlib import Path

import requests


def get(url, **params):
    result = requests.get(url, params=params, timeout=60)
    result.raise_for_status()
    return result


def mapping_lines():
    tables = {
        "interpro2go": ["InterPro:" + key for key in
                        ("IPR000602", "IPR011682", "IPR015341", "IPR037094", "IPR011013", "IPR011330")],
        "ec2go": ["EC:3.2.1.114"],
        "uniprotkb_sl2go": ["UniProtKB-SubCell:SL-0134"],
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


def rhea():
    query = """SELECT ?equation ?ec ?go WHERE {
      <http://rdf.rhea-db.org/56052> <http://rdf.rhea-db.org/equation> ?equation ;
                                     <http://rdf.rhea-db.org/ec> ?ec ;
                                     <http://www.w3.org/2000/01/rdf-schema#seeAlso> ?go .
      FILTER (STRSTARTS(STR(?go), "http://purl.obolibrary.org/obo/GO_"))
    }"""
    response = get("https://sparql.rhea-db.org/sparql", query=query, format="json")
    for row in response.json()["results"]["bindings"]:
        ec = row["ec"]["value"].split("/")[-1]
        go = row["go"]["value"].split("/")[-1].replace("GO_", "GO:")
        yield "Rhea cross-reference", "RHEA:56052", f"RHEA:56052 | EC:{ec} | seeAlso {go}", response.url
        yield "Rhea equation", "RHEA:56052", row["equation"]["value"], response.url


def ontology_and_donor():
    for term in ("GO:0016799", "GO:0004572", "GO:0006491"):
        url = "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/" + term
        record, = get(url).json()["results"]
        yield "QuickGO definition", term, f"{term} | {record['name']} | {record['definition']['text']}", url
    url = "https://rest.uniprot.org/uniprotkb/Q8BRK9.json"
    mouse = get(url).json()
    for ref in mouse["uniProtKBCrossReferences"]:
        fields = {p["key"]: p["value"] for p in ref.get("properties", [])}
        protein = fields.get("ProteinId", "")
        if ref["database"] == "Ensembl" and protein.split(".")[0] == "ENSMUSP00000095949":
            line = [mouse["primaryAccession"], mouse["organism"]["scientificName"],
                    mouse["genes"][0]["geneName"]["value"], ref["id"], protein, fields["GeneId"]]
            yield "Ensembl donor cross-reference", "Q8BRK9", " | ".join(line), url
            return
    raise ValueError("Ensembl donor cross-reference is missing")


def rule_inputs():
    url = "https://rest.uniprot.org/arba/ARBA00026777.json"
    human = get("https://rest.uniprot.org/uniprotkb/P49641.json").json()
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
            yield "ARBA matched inputs", "ARBA00026777", "P49641 | " + " AND ".join(inputs), url


def reactome():
    base = "https://reactome.org/ContentService/data/query/"
    event = get(base + "R-HSA-975814").json()
    catalyst, = event["catalystActivity"]
    activity = get(base + str(catalyst["dbId"])).json()
    collection = get(base + activity["physicalEntity"]["stId"]).json()
    for member in collection["hasMember"]:
        complex_ = get(base + member["stId"]).json()
        for component in complex_["hasComponent"]:
            if component["schemaClass"] != "EntityWithAccessionedSequence":
                continue
            protein = get(base + component["stId"]).json()
            if protein["referenceEntity"]["identifier"] == "P49641":
                evidence = [event["stIdVersion"], collection["displayName"], member["displayName"],
                            protein["displayName"], protein["stIdVersion"], "UniProtKB:P49641"]
                yield "Reactome catalyst", event["stId"], " | ".join(evidence), base + event["stId"]
                return
    raise ValueError("P49641 is absent from the MAN2 catalyst set")


def bioplex():
    url = "https://bioplex.hms.harvard.edu/data/BioPlex_293T_Network_10K_Dec_2019.tsv"
    for row in csv.DictReader(get(url).text.splitlines(), delimiter="\t"):
        if {row["UniprotA"], row["UniprotB"]} == {"P49641-3", "Q9UBX8"}:
            partners = [row[k] for k in ("UniprotA", "SymbolA", "UniprotB", "SymbolB")]
            yield "BioPlex 293T", "PMID:33961781", " | ".join([*partners, "pInt " + row["pInt"]]), url
            return
    raise ValueError("MAN2A2–B4GALT6 pair missing from the 293T network")


if __name__ == "__main__":
    rows = [*mapping_lines(), *rhea(), *ontology_and_donor(), *rule_inputs(), *reactome(), *bioplex()]
    with Path(__file__).with_name("records.tsv").open("w", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "record", "evidence", "url"))
        writer.writerows(rows)
