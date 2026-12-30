"""Read MARS2's mapping inputs and resolve its own catalyst in the Reactome pathway."""
import csv
import sys
import requests

ACC = "Q96GW9"
EXTERNAL2GO = "https://current.geneontology.org/ontology/external2go/"
REACTOME = "https://reactome.org/ContentService/data/query/"
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")

def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response

def mapping_lines():
    terms = {
        "interpro2go": {"InterPro:" + term for term in ("IPR009080", "IPR014758", "IPR015413", "IPR023457", "IPR033911")},
        "ec2go": {"EC:6.1.1.10"}, "rhea2go": {"RHEA:13481"},
        "uniprotkb_sl2go": {"UniProtKB-SubCell:SL-0170"},
    }
    for dataset, wanted in terms.items():
        for line in get(EXTERNAL2GO + dataset).text.splitlines():
            prefix = line.split(" ", 1)[0]
            if prefix in wanted:
                writer.writerow(["GO mapping", prefix, dataset, line])

def rule_inputs():
    human = get("https://rest.uniprot.org/uniprotkb/" + ACC + ".json").json()
    rule = get("https://rest.uniprot.org/arba/ARBA00026962.json").json()
    inputs = {"taxon": set(human["organism"]["lineage"]) | {"Homo sapiens"}}
    for record in human["uniProtKBCrossReferences"]:
        inputs.setdefault(record["database"] + " id", set()).add(record["id"])
    for index, group in enumerate(rule["mainRule"]["conditionSets"], 1):
        matched = []
        for cond in group["conditions"]:
            values = {item["value"] for item in cond["conditionValues"]}
            hits = values & inputs.get(cond["type"], set())
            if bool(hits) == cond.get("isNegative", False):
                break
            matched.append(cond["type"] + " " + ", ".join(sorted(hits or values)))
        else:
            writer.writerow(["ARBA", "ARBA00026962", ACC+" condition set " + str(index), " and ".join(matched)])
    for comment in human["comments"]:
        if comment["commentType"] == "CATALYTIC ACTIVITY":
            reaction = comment["reaction"]
            writer.writerow(["UniProt", ACC, "reaction", reaction["name"]+"; EC "+reaction["ecNumber"]])
    obsolete = get("https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0006431").json()["results"][0]
    writer.writerow(["QuickGO", obsolete["id"], obsolete["name"], obsolete["comment"]])
    for key in ("replacements", "replacedBy"):
        for item in obsolete.get(key, []):
            writer.writerow(["QuickGO",obsolete["id"],key,str(item)])

def reactome():
    pathway = get(REACTOME+"R-HSA-379726").json()
    event = get(REACTOME+"R-HSA-380157").json()
    assert event["dbId"] in {r["dbId"] for r in pathway["hasEvent"]}
    writer.writerow(["Reactome",pathway["stId"],"hasEvent",event["stId"]+" "+event["displayName"]])
    for cat in event["catalystActivity"]:
        enzyme = get(REACTOME+str(cat["dbId"])).json()["physicalEntity"]
        entity = get(REACTOME+str(enzyme["dbId"])).json()
        reference = get(REACTOME+str(entity["referenceEntity"]["dbId"])).json()
        assert reference["identifier"] == ACC
        writer.writerow(["Reactome",event["stId"],"catalyst",f'{cat["dbId"]} -> {entity["stId"]} {entity["displayName"]} -> UniProtKB:{ACC}'])
        for compartment in entity["compartment"]:
            writer.writerow(["Reactome",entity["stId"],"compartment",compartment["displayName"]+" GO:"+compartment["accession"]])
    for r in event["input"] + event["output"]:
        writer.writerow(["Reactome",event["stId"],"participant",r["stId"]+" "+r["displayName"]])

if __name__ == "__main__":
    writer.writerow(["resource","identifier","field","value"])
    mapping_lines()
    rule_inputs()
    reactome()
