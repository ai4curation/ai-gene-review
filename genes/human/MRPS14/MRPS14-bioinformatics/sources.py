"""Retrieve the GO mappings, HPA ICC/IF calls and IntAct interaction study for human MRPS14."""

import csv
import sys
from xml.etree import ElementTree

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

session = requests.Session()
session.mount(
    "https://",
    HTTPAdapter(max_retries=Retry(total=3, backoff_factor=1, status_forcelist=[429, 502, 503, 504])),
)
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["source", "identifier", "field", "value"])


def get(url):
    resp = session.get(url, timeout=45)
    resp.raise_for_status()
    return resp


for name, prefix in [
    ("interpro2go", "InterPro:IPR001209 "),
    ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 "),
]:
    text = get("https://current.geneontology.org/ontology/external2go/" + name).text
    for line in text.splitlines():
        if line.startswith(prefix):
            writer.writerow(["GO mapping", prefix.strip(), name, line])

atlas = ElementTree.fromstring(get("https://www.proteinatlas.org/ENSG00000120333.xml").content)
for assay in atlas.findall(".//cellExpression[@technology='ICC/IF']"):
    score = assay.find("verification[@type='reliability']")
    if score is not None:
        writer.writerow(["HPA", "MRPS14", "gene-level ICC/IF reliability", score.text])
for antibody in atlas.findall(".//antibody"):
    for sample in antibody.findall("cellExpression/subAssay[@subtype='human cell lines']/data"):
        for loc in sample.findall("location"):
            writer.writerow(["HPA", antibody.get("id"), sample.findtext("cellLine"), loc.text])

partners = {"P06396", "P22607", "Q9UMX0", "Q9Y649"}
page = 0
pairs = {}
while True:
    response = session.post(
        "https://www.ebi.ac.uk/intact/ws/interaction/list",
        params={"query": "O60783", "draw": 1, "page": page, "pageSize": 100},
        timeout=60,
    )
    response.raise_for_status()
    listing = response.json()
    for item in listing["data"]:
        accs = {item[k].split("-")[0] for k in ("uniqueIdA", "uniqueIdB")}
        if (
            item["negative"]
            or "O60783" not in accs
            or str(item["publicationPubmedIdentifier"]) != "32814053"
        ):
            continue
        for p in partners & accs:
            pairs[p, item["ac"]] = item["detectionMethod"]
    page += 1
    if page * 100 >= listing["recordsFiltered"]:
        break
    if not listing["data"]:
        raise ValueError("Truncated IntAct response")
for (p, ac), method in sorted(pairs.items()):
    writer.writerow(["IntAct", "PMID:32814053", "O60783 / " + p, ac + " / " + method])
