"""Look up bL36m gene identifiers, human localization assays and deposited chain assignments."""

from xml.etree import ElementTree

import requests


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


protein = "Q9P0J6"
for code in ("3j7y", "3j9m", "5ool", "5oom", "7qi4", "6zm5"):
    api = "https://www.ebi.ac.uk/pdbe/api/"
    info = get(api + "mappings/uniprot/" + code).json()[code]["UniProt"].get(protein)
    if info is None:
        print("PDBe", code, protein, "no SIFTS chain mapping", sep="\t")
        continue
    molecules = get(api + "pdb/entry/molecules/" + code).json()[code]
    mappings = {(m["chain_id"], m["entity_id"]) for m in info["mappings"]}
    for chain, entity_id in sorted(mappings):
        (entity,) = [m for m in molecules if m["entity_id"] == entity_id and chain in m["in_chains"]]
        print("PDBe", code, protein, chain, entity["molecule_name"][0], sep="\t")

hpa = ElementTree.fromstring(get("https://www.proteinatlas.org/ENSG00000171421.xml").content)
entry = hpa.find("entry")
summary = entry.find("cellExpression[@technology='ICC/IF']")
print("HPA", entry.get("version"), "MRPL36", "gene-level reliability",
      summary.findtext("verification[@type='reliability']"), summary.findtext("summary"), sep="\t")
for ab in entry.findall("antibody"):
    for data in ab.findall("cellExpression[@technology='ICC/IF']//data"):
        cell = data.findtext("cellLine")
        for loc in data.findall("location"):
            print("HPA antibody", ab.get("id"), cell, loc.get("GOId"), loc.text, sep="\t")

for name, prefix in (("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 "), ("interpro2go", "InterPro:IPR000473 "), ("interpro2go", "InterPro:IPR035977 ")):
    table = get("https://current.geneontology.org/ontology/external2go/" + name).text
    lines = [line for line in table.splitlines() if line.startswith(prefix)]
    if not lines:
        raise ValueError(f"Missing source mapping for {prefix}")
    for line in lines:
        print(line)

ena = get("https://www.ebi.ac.uk/ena/browser/api/embl/AB049654").text
for tag in ("ID   ", "DE   ", "RX   ", "FT                   /protein_id="):
    values = [line[len(tag):].strip() for line in ena.splitlines() if line.startswith(tag)]
    print("ENA", "AB049654", tag.strip(), " ".join(values), sep="\t")
