"""Print source mappings and HPA immunofluorescence observations for human LEO1."""
import json
from xml.etree import ElementTree
import requests


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response.content


for table, prefix in (("interpro2go", "InterPro:IPR007149 "), ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0191 ")):
    data = get("https://current.geneontology.org/ontology/external2go/" + table)
    for line in data.decode().splitlines():
        if line.startswith(prefix):
            print(line)

entry = ElementTree.fromstring(get("https://www.proteinatlas.org/ENSG00000166477.xml")).find("entry")
icc = entry.find('cellExpression[@technology="ICC/IF"]')
print("HPA", "LEO1", "ICC/IF gene reliability", icc.findtext('verification[@type="reliability"]'), icc.findtext("summary"), sep="\t")
for antibody in entry.findall("antibody"):
    for assay in antibody.findall('cellExpression[@technology="ICC/IF"]/subAssay'):
        for data in assay.findall("data"):
            sites = [loc.text for loc in data.findall("location")]
            if sites:
                print("HPA", antibody.get("id"), data.findtext("cellLine"), ", ".join(sites), sep="\t")
        for validation in assay.iter("verification"):
            if validation.get("description"):
                print("HPA", antibody.get("id"), validation.get("description"), validation.text, sep="\t")

vip4 = json.loads(get("https://rest.uniprot.org/uniprotkb/Q9FNQ0.json"))
for comment in vip4["comments"]:
    if comment["commentType"] == "SUBUNIT":
        for text in comment["texts"]:
            print("UniProtKB:Q9FNQ0", "Arabidopsis thaliana", "SUBUNIT", text["value"], sep="\t")
