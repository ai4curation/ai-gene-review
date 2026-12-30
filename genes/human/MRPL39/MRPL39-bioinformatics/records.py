"""Look up mL39 gene identifiers, human localization assays and deposited chain assignments."""

from xml.etree import ElementTree

import requests


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


protein = "Q9NYK5"
for code in ("3j7y", "3j9m", "5ool", "5oom", "7qi4", "6zm5"):
    api = "https://www.ebi.ac.uk/pdbe/api/"
    info = get(api + "mappings/uniprot/" + code).json()[code]["UniProt"][protein]
    molecules = get(api + "pdb/entry/molecules/" + code).json()[code]
    mappings = {(m["chain_id"], m["entity_id"]) for m in info["mappings"]}
    for chain, entity_id in sorted(mappings):
        (entity,) = [m for m in molecules if m["entity_id"] == entity_id and chain in m["in_chains"]]
        print("PDBe", code, protein, chain, entity["molecule_name"][0], sep="\t")

hpa = ElementTree.fromstring(get("https://www.proteinatlas.org/ENSG00000154719.xml").content)
entry = hpa.find("entry")
summary = entry.find("cellExpression[@technology='ICC/IF']")
print("HPA", entry.get("version"), "MRPL39", "gene-level reliability",
      summary.findtext("verification[@type='reliability']"), summary.findtext("summary"), sep="\t")
for ab in entry.findall("antibody"):
    for data in ab.findall("cellExpression[@technology='ICC/IF']//data"):
        cell = data.findtext("cellLine")
        for loc in data.findall("location"):
            print("HPA antibody", ab.get("id"), cell, loc.get("GOId"), loc.text, sep="\t")
