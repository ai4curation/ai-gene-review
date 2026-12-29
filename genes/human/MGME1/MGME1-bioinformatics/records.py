"""Read source terms, conditions, HPA staining, and Reactome catalyst identity."""

from xml.etree import ElementTree
import requests


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


def emit(*values):
    print(*values, sep="\t")


hpa = ElementTree.fromstring(
    get("https://www.proteinatlas.org/ENSG00000125871.xml").content
).find("entry")
assert hpa.findtext("name") == "MGME1"
for expr in hpa.findall("cellExpression"):
    emit("HPA", "gene-level IF reliability", expr.findtext("verification"))
for antibody in hpa.findall("antibody"):
    for data in antibody.findall("cellExpression/subAssay/data"):
        emit(
            "HPA",
            antibody.get("id"),
            data.findtext("cellLine"),
            *[x.text for x in data.findall("location")],
        )
url = "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0017108"
emit("QuickGO", "GO:0017108", get(url).json()["results"][0]["definition"]["text"])
base = "https://reactome.org/ContentService/data/query/"
reaction = get(base + "R-HSA-9914870").json()
pathway = get(base + "R-HSA-9913635").json()
assert any(e["dbId"] == reaction["dbId"] for e in pathway["hasEvent"])
for catalyst in reaction["catalystActivity"]:
    entity = get(base + str(catalyst["dbId"])).json()["physicalEntity"]
    record = get(base + str(entity["dbId"])).json()["referenceEntity"]
    emit(
        "Reactome",
        pathway["stId"],
        reaction["stId"],
        catalyst["dbId"],
        entity["stId"],
        entity["displayName"],
        record["identifier"],
    )
rec = get("https://rest.uniprot.org/uniprotkb/Q9BQP7.json").json()
ids = {x["id"] for x in rec["uniProtKBCrossReferences"]}
taxa = set(rec["organism"]["lineage"])
for name, endpoint in [("ARBA00029008", "arba"), ("UR000369133", "unirule")]:
    rule = get(f"https://rest.uniprot.org/{endpoint}/{name}.json").json()
    for part in [rule["mainRule"], *rule.get("otherRules", [])]:
        matched = False
        for condset in part["conditionSets"]:
            conds = condset["conditions"]
            values = []
            for c in conds:
                keys = [v["value"] for v in c.get("conditionValues", [])]
                if (
                    c["type"] == "fragment"
                    and c.get("isNegative")
                    and rec.get("proteinDescription", {}).get("flag") != "Fragment"
                ):
                    values.append("non-fragment")
                elif not c.get("isNegative") and any(
                    v in (taxa if c["type"] == "taxon" else ids) for v in keys
                ):
                    values.append(",".join(v for v in keys if v in taxa or v in ids))
                else:
                    break
            else:
                matched = True
                emit(name, "Q9BQP7", "matched conditions", *values)
        if matched and endpoint == "unirule":
            for annot in part["annotations"]:
                comment = annot.get("comment", {})
                if comment.get("commentType") == "FUNCTION":
                    for value in comment["texts"]:
                        emit(name, "function", value["value"])
                for loc in comment.get("subcellularLocations", []):
                    emit(name, "location", loc["location"]["value"])
                if (
                    "dbReference" in annot
                    and annot["dbReference"].get("database") == "GO"
                ):
                    emit(name, "GO mapping", annot["dbReference"]["id"])

mapping = get(
    "https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go"
).text
print(
    next(
        line
        for line in mapping.splitlines()
        if line.startswith("UniProtKB-SubCell:SL-0173 ")
    )
)
