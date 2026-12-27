"""Extract MED27 antibody observations, controlled mappings and Reactome compartments."""
from xml.etree import ElementTree
import requests
import sys
import csv

s = requests.Session()
w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
w.writerow(["source", "record", "field", "sample", "value", "context"])
for name, prefix in [("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0191"), ("interpro2go", "InterPro:IPR021627")]:
    resp = s.get("https://current.geneontology.org/ontology/external2go/" + name, timeout=40)
    resp.raise_for_status()
    matches = [x for x in resp.text.splitlines() if x.startswith(prefix+" ")]
    if not matches:
        raise ValueError(prefix)
    for line in matches:
        w.writerow(["GO mapping", prefix, "external2go", name, line, "mapping"])
resp = s.get("https://www.proteinatlas.org/ENSG00000160563.xml", timeout=40)
resp.raise_for_status()
root = ElementTree.fromstring(resp.content)
for ab in root.findall(".//antibody"):
    for assay in ab.findall("cellExpression/subAssay"):
        if assay.get("subtype") != "human cell lines":
            continue
        for obs in assay.findall("data"):
            for site in obs.findall("location"):
                w.writerow(["HPA", ab.get("id"), "ICC/IF", obs.findtext("cellLine"),
                            site.text, assay.findtext("verification")])
for item in ["R-HSA-212380", "R-HSA-9836857", "R-HSA-9843120"]:
    resp = s.get("https://reactome.org/ContentService/data/query/" + item, timeout=25)
    resp.raise_for_status()
    data = resp.json()
    for c in data.get("compartment", []):
        w.writerow(["Reactome", item, "event compartment", data["speciesName"], c["displayName"], c.get("accession")])
