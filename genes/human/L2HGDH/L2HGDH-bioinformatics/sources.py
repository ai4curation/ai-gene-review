"""Extract mappings, antibody data and Reactome catalyst identity for human L2HGDH."""
import csv
import sys
from xml.etree import ElementTree
import requests

HUMAN = "Q9H9P8"
UNIPROT = "https://rest.uniprot.org/"
REACTOME = "https://reactome.org/ContentService/data/query/"
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")

def get(base, path):
    response = requests.get(base + path, timeout=60)
    response.raise_for_status()
    return response

def mapping_lines():
    root = "https://current.geneontology.org/ontology/external2go/"
    for db, identifier in [("ec2go", "EC:1.1.99.2"), ("rhea2go", "RHEA:21252"),
                           ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173")]:
        for line in get(root, db).text.splitlines():
            if line.split(" ", 1)[0] == identifier:
                writer.writerow(["GO mapping", identifier, db, line])

def uniprot():
    human = get(UNIPROT, "uniprotkb/" + HUMAN + ".json").json()
    mouse = get(UNIPROT, "uniprotkb/Q91YP0.json").json()
    for key in mouse["uniProtKBCrossReferences"]:
        if key["database"] == "Ensembl":
            fields = [prop["value"] for prop in key.get("properties", [])]
            if any("ENSMUSP00000021370" in field for field in fields):
                writer.writerow(["Ensembl", key["id"], "mouse L2hgdh", "Q91YP0 " + " ".join(fields)])
    for comment in human["comments"]:
        if comment["commentType"] == "FUNCTION":
            for text in comment["texts"]:
                writer.writerow(["UniProt", HUMAN, "function", text["value"]])
        if comment["commentType"] == "CATALYTIC ACTIVITY":
            reaction = comment["reaction"]
            writer.writerow(["UniProt", HUMAN, "reaction", reaction["name"] + "; EC " + reaction["ecNumber"]])
    inputs = {"taxon": set(human["organism"]["lineage"]) | {"Homo sapiens"}}
    for item in human["uniProtKBCrossReferences"]:
        inputs.setdefault(item["database"] + " id", set()).add(item["id"])
    rule = get(UNIPROT, "arba/ARBA00090718.json").json()
    for index, group in enumerate(rule["mainRule"]["conditionSets"], 1):
        matched = []
        for condition in group["conditions"]:
            values = {v["value"] for v in condition["conditionValues"]}
            hits = values & inputs.get(condition["type"], set())
            if bool(hits) == condition.get("isNegative", False):
                break
            matched.append(condition["type"] + " " + ", ".join(sorted(hits or values)))
        else:
            writer.writerow(["ARBA", "ARBA00090718", HUMAN + " condition set " + str(index), " and ".join(matched)])

def hpa():
    atlas = ElementTree.fromstring(get("https://www.proteinatlas.org/", "ENSG00000087299.xml").content)
    for assay in atlas.findall(".//cellExpression[@technology='ICC/IF']"):
        grade = assay.find("verification[@type='reliability']")
        if grade is not None:
            writer.writerow(["HPA", "L2HGDH", "gene-level ICC/IF reliability", grade.text])
    for antibody in atlas.findall(".//antibody"):
        for datum in antibody.findall("cellExpression/subAssay[@subtype='human cell lines']/data"):
            for location in datum.findall("location"):
                writer.writerow(["HPA", antibody.get("id"), datum.findtext("cellLine"), location.text])
def reactome():
    pathway = get(REACTOME, "R-HSA-880009").json()
    event = get(REACTOME, "R-HSA-880050").json()
    assert event["dbId"] in {r["dbId"] for r in pathway["hasEvent"]}
    writer.writerow(["Reactome",pathway["stId"],"hasEvent",event["stId"]+" "+event["displayName"]])
    for cat in event["catalystActivity"]:
        enzyme = get(REACTOME, str(cat["dbId"])).json()["physicalEntity"]
        entity = get(REACTOME, str(enzyme["dbId"])).json()
        reference = get(REACTOME, str(entity["referenceEntity"]["dbId"])).json()
        assert reference["identifier"] == HUMAN
        writer.writerow(["Reactome",event["stId"],"catalyst",f'{cat["dbId"]} -> {entity["stId"]} {entity["displayName"]} -> UniProtKB:{HUMAN}'])
        for compartment in entity["compartment"]:
            writer.writerow(["Reactome",entity["stId"],"compartment",compartment["displayName"]+" GO:"+compartment["accession"]])
    for r in event["input"] + event["output"]:
        writer.writerow(["Reactome",event["stId"],"participant",r["stId"]+" "+r["displayName"]])

if __name__ == "__main__":
    writer.writerow(["resource", "identifier", "field", "value"])
    mapping_lines()
    uniprot()
    hpa()
    reactome()
