"""Look up mL53 gene identifiers, human localization assays and deposited chain assignments."""

from xml.etree import ElementTree

import requests


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


protein = "Q96EL3"
for code in ("3j7y", "3j9m", "5ool", "5oom", "7qi4", "6zm5"):
    api = "https://www.ebi.ac.uk/pdbe/api/"
    info = get(api + "mappings/uniprot/" + code).json()[code]["UniProt"][protein]
    molecules = get(api + "pdb/entry/molecules/" + code).json()[code]
    mappings = {(m["chain_id"], m["entity_id"]) for m in info["mappings"]}
    for chain, entity_id in sorted(mappings):
        (entity,) = [m for m in molecules if m["entity_id"] == entity_id and chain in m["in_chains"]]
        print("PDBe", code, protein, chain, entity["molecule_name"][0], sep="\t")

    if code in ("3j7y", "7qi4"):
        publications = get(api + "pdb/entry/publications/" + code).json()[code]
        citations = {(ref["pubmed_id"], ref["doi"], ref["title"]) for ref in publications if ref.get("pubmed_id")}
        for pmid, doi, title in sorted(citations):
            print("PDBe publication", code, "PMID:" + str(pmid), doi, title, sep="\t")

hpa = ElementTree.fromstring(get("https://www.proteinatlas.org/ENSG00000204822.xml").content)
entry = hpa.find("entry")
summary = entry.find("cellExpression[@technology='ICC/IF']")
print("HPA", entry.get("version"), "MRPL53", "gene-level reliability",
      summary.findtext("verification[@type='reliability']"), summary.findtext("summary"), sep="\t")
for ab in entry.findall("antibody"):
    for data in ab.findall("cellExpression[@technology='ICC/IF']//data"):
        cell = data.findtext("cellLine")
        for loc in data.findall("location"):
            print("HPA antibody", ab.get("id"), cell, loc.get("GOId"), loc.text, sep="\t")

for name, prefix in (("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 "),):
    table = get("https://current.geneontology.org/ontology/external2go/" + name).text
    lines = [line for line in table.splitlines() if line.startswith(prefix)]
    if not lines:
        raise ValueError(f"Missing source mapping for {prefix}")
    for line in lines:
        print(line)

protein_record = get("https://rest.uniprot.org/uniprotkb/Q96EL3.json").json()
refs = {ref["id"] for ref in protein_record["uniProtKBCrossReferences"]}
lineage = get("https://rest.uniprot.org/taxonomy/9606.json").json()["lineage"]
taxa = {str(n["taxonId"]) for n in lineage} | {"9606"}
rule = get("https://rest.uniprot.org/arba/ARBA00028608").json()
for number, case in enumerate(rule["mainRule"]["conditionSets"], 1):
    conditions = []
    for condition in case["conditions"]:
        kind = condition["type"]
        if kind == "taxon":
            hits = [v["value"] for v in condition["conditionValues"] if v["cvId"] in taxa]
        elif kind in ("FunFam id", "PANTHER id", "InterPro id"):
            hits = [v["value"] for v in condition["conditionValues"] if v["value"] in refs]
        else:
            raise ValueError(f"Unexpected ARBA condition type: {kind}")
        if bool(hits) == condition["isNegative"]:
            break
        conditions.extend(hits)
    else:
        print("ARBA input", rule["modifiedDate"], "ARBA00028608", number, protein, *conditions, sep="\t")

alias = get("https://rest.uniprot.org/uniprotkb/Q9NVS2.json").json()
names = alias["proteinDescription"]
print("UniProt partner", alias["primaryAccession"], names["recommendedName"]["fullName"]["value"],
      *(alt["fullName"]["value"] for alt in names["alternativeNames"]), sep="\t")

code = "6xyw"
maps = get(api + "mappings/uniprot/" + code).json()[code]["UniProt"]["Q940G3"]
mols = get(api + "pdb/entry/molecules/" + code).json()[code]
for chain, entity in sorted({(v["chain_id"], v["entity_id"]) for v in maps["mappings"]}):
    mol, = [m for m in mols if m["entity_id"] == entity and chain in m["in_chains"]]
    print("PDBe reference sequence", code, chain, "Q940G3", mol["molecule_name"][0],
          mol["source"][0]["organism_scientific_name"], sep="\t")
