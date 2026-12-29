"""Read LARS2's mapping inputs and resolve its own catalyst in the Reactome pathway."""

import csv
import sys
import requests
from urllib3.util.retry import Retry

ACC = "Q15031"
EXTERNAL2GO = "https://current.geneontology.org/ontology/external2go/"
REACTOME = "https://reactome.org/ContentService/data/query/"
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")


def get(url):
    session = requests.Session()
    session.mount(
        "https://",
        requests.adapters.HTTPAdapter(
            max_retries=Retry(
                total=3, backoff_factor=1, status_forcelist=(429, 502, 503, 504)
            )
        ),
    )
    response = session.get(url, timeout=60)
    response.raise_for_status()
    return response


def mapping_lines():
    terms = {
        "interpro2go": {
            "InterPro:" + term
            for term in (
                "IPR001412",
                "IPR002300",
                "IPR002302",
                "IPR009008",
                "IPR009080",
                "IPR013155",
                "IPR025709",
            )
        },
        "ec2go": {"EC:6.1.1.4"},
        "rhea2go": {"RHEA:11688"},
        "uniprotkb_sl2go": {"UniProtKB-SubCell:SL-0170"},
    }
    for dataset, wanted in terms.items():
        for line in get(EXTERNAL2GO + dataset).text.splitlines():
            prefix = line.split(" ", 1)[0]
            if prefix in wanted:
                writer.writerow(["GO mapping", prefix, dataset, line])


def rule_inputs():
    human = get("https://rest.uniprot.org/uniprotkb/" + ACC + ".json").json()
    rule = get("https://rest.uniprot.org/arba/ARBA00028628.json").json()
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
            writer.writerow(
                [
                    "ARBA",
                    "ARBA00028628",
                    ACC + " condition set " + str(index),
                    " and ".join(matched),
                ]
            )
    for comment in human["comments"]:
        if comment["commentType"] == "CATALYTIC ACTIVITY":
            reaction = comment["reaction"]
            writer.writerow(
                [
                    "UniProt",
                    ACC,
                    "reaction",
                    reaction["name"] + "; EC " + reaction["ecNumber"],
                ]
            )
    obsolete = get(
        "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0006429"
    ).json()["results"][0]
    writer.writerow(["QuickGO", obsolete["id"], obsolete["name"], obsolete["comment"]])
    for key in ("replacements", "replacedBy"):
        for item in obsolete.get(key, []):
            writer.writerow(["QuickGO", obsolete["id"], key, str(item)])


def reactome():
    pathway = get(REACTOME + "R-HSA-379726").json()
    event = get(REACTOME + "R-HSA-380200").json()
    assert event["dbId"] in {r["dbId"] for r in pathway["hasEvent"]}
    writer.writerow(
        [
            "Reactome",
            pathway["stId"],
            "hasEvent",
            event["stId"] + " " + event["displayName"],
        ]
    )
    for cat in event["catalystActivity"]:
        enzyme = get(REACTOME + str(cat["dbId"])).json()["physicalEntity"]
        entity = get(REACTOME + str(enzyme["dbId"])).json()
        reference = get(REACTOME + str(entity["referenceEntity"]["dbId"])).json()
        assert reference["identifier"] == ACC
        writer.writerow(
            [
                "Reactome",
                event["stId"],
                "catalyst",
                f"{cat['dbId']} -> {entity['stId']} {entity['displayName']} -> UniProtKB:{ACC}",
            ]
        )
        for compartment in entity["compartment"]:
            writer.writerow(
                [
                    "Reactome",
                    entity["stId"],
                    "compartment",
                    compartment["displayName"] + " GO:" + compartment["accession"],
                ]
            )
    for r in event["input"] + event["output"]:
        writer.writerow(
            [
                "Reactome",
                event["stId"],
                "participant",
                r["stId"] + " " + r["displayName"],
            ]
        )


if __name__ == "__main__":
    writer.writerow(["resource", "identifier", "field", "value"])
    mapping_lines()
    rule_inputs()
    reactome()
    relation = get(
        "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0106074"
    ).json()["results"][0]
    for child in relation.get("children", []):
        if child["id"] == "GO:0002161":
            writer.writerow(
                [
                    "QuickGO",
                    child["id"],
                    child["relation"],
                    relation["id"] + " " + relation["name"],
                ]
            )
