"""Resolve human METTL23's annotation-rule inputs, ortholog IDs and imaging records."""
import csv
import sys
from xml.etree import ElementTree
import requests

w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
HUMAN = "Q86XA0"
MOUSE = "A2AA28"
BASE = "https://rest.uniprot.org/"
RULES = ("ARBA00028334", "ARBA00026330", "ARBA00026971", "ARBA00028902")

def get(url):
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    return r

def records():
    human = get(BASE + "uniprotkb/" + HUMAN + ".json").json()
    mouse = get(BASE + "uniprotkb/" + MOUSE + ".json").json()
    w.writerow(["UniProt", MOUSE, "identity", mouse["organism"]["scientificName"]+" "+mouse["genes"][0]["geneName"]["value"]])
    for x in mouse["uniProtKBCrossReferences"]:
        if x["database"] == "Ensembl":
            properties = [kv["value"] for kv in x.get("properties", [])]
            if "ENSMUSP00000101978" in " ".join(properties):
                w.writerow(["Ensembl",x["id"],"mouse Mettl23",MOUSE+" "+" ".join(properties)])
    for c in mouse["comments"]:
        if c["commentType"] == "SUBCELLULAR LOCATION":
            for s in c["note"]["texts"]:
                w.writerow(["UniProt",MOUSE,"location note",s["value"]+" | "+" ".join(e["source"]+":"+e["id"] for e in s["evidences"] if "id" in e)])
        if c["commentType"] == "FUNCTION":
            for s in c["texts"]:
                w.writerow(["UniProt",MOUSE,"function",s["value"]])
    for db,ids in {"ec2go":{"EC:2.1.1.319"}, "rhea2go":{"RHEA:48096"},"uniprotkb_sl2go":{"UniProtKB-SubCell:SL-0191","UniProtKB-SubCell:SL-0086"}}.items():
        for line in get("https://current.geneontology.org/ontology/external2go/"+db).text.splitlines():
            if line.split(" ",1)[0] in ids:
                w.writerow(["GO mapping",line.split(" ",1)[0],db,line])
    for c in human["comments"]:
        if c["commentType"] == "CATALYTIC ACTIVITY":
            w.writerow(["UniProt",HUMAN,"reaction",c["reaction"]["name"]+"; EC "+c["reaction"]["ecNumber"]])
    inputs={"taxon":set(human["organism"]["lineage"])|{"Homo sapiens"}}
    for x in human["uniProtKBCrossReferences"]:
        inputs.setdefault(x["database"]+" id",set()).add(x["id"])
    for uid in RULES:
        rule=get(BASE+"arba/"+uid+".json").json()
        matched_groups=0
        for index,group in enumerate(rule["mainRule"]["conditionSets"],1):
            matched=[]
            for condition in group["conditions"]:
                values={v["value"] for v in condition["conditionValues"]}
                common=values&inputs.get(condition["type"],set())
                if bool(common)==condition.get("isNegative",False):
                    break
                matched.append(condition["type"]+" "+", ".join(sorted(common or values)))
            else:
                matched_groups+=1
                w.writerow(["ARBA",uid,HUMAN+" condition set "+str(index)," and ".join(matched)])
        if matched_groups == 0:
            raise ValueError(f"No matching condition set for {uid}")
    atlas=ElementTree.fromstring(get("https://www.proteinatlas.org/ENSG00000181038.xml").content)
    for assay in atlas.findall(".//cellExpression[@technology='ICC/IF']"):
        grade=assay.find("verification[@type='reliability']")
        if grade is not None:
            w.writerow(["HPA","METTL23","gene-level ICC/IF reliability",grade.text])
    for ab in atlas.findall(".//antibody"):
        for sample in ab.findall("cellExpression/subAssay[@subtype='human cell lines']/data"):
            for loc in sample.findall("location"):
                w.writerow(["HPA",ab.get("id"),sample.findtext("cellLine"),loc.text])

if __name__ == "__main__":
    w.writerow(["resource","identifier","field","value"])
    records()
