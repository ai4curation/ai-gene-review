"""Look up mL52 gene identifiers, human localization assays and deposited chain assignments."""

from xml.etree import ElementTree

import requests


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


protein = "Q86TS9"
for code in ("3j7y", "7qh6", "7qh7", "5ool", "5oom", "7qi4", "6zm5"):
    api = "https://www.ebi.ac.uk/pdbe/api/"
    info = get(api + "mappings/uniprot/" + code).json()[code]["UniProt"][protein]
    molecules = get(api + "pdb/entry/molecules/" + code).json()[code]
    mappings = {(m["chain_id"], m["entity_id"]) for m in info["mappings"]}
    for chain, entity_id in sorted(mappings):
        (entity,) = [m for m in molecules if m["entity_id"] == entity_id and chain in m["in_chains"]]
        print("PDBe", code, protein, chain, entity["molecule_name"][0], sep="\t")

hpa = ElementTree.fromstring(get("https://www.proteinatlas.org/ENSG00000172590.xml").content)
entry = hpa.find("entry")
summary = entry.find("cellExpression[@technology='ICC/IF']")
print("HPA", entry.get("version"), "MRPL52", "gene-level reliability",
      summary.findtext("verification[@type='reliability']"), summary.findtext("summary"), sep="\t")
for ab in entry.findall("antibody"):
    for data in ab.findall("cellExpression[@technology='ICC/IF']//data"):
        cell = data.findtext("cellLine")
        for loc in data.findall("location"):
            print("HPA antibody", ab.get("id"), cell, loc.get("GOId"), loc.text, sep="\t")

for name, prefix in (("interpro2go", "InterPro:IPR034596 "), ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 ")):
    table = get("https://current.geneontology.org/ontology/external2go/" + name).text
    lines = [line for line in table.splitlines() if line.startswith(prefix)]
    if not lines:
        raise ValueError(f"Missing source mapping for {prefix}")
    for line in lines:
        print(line)

for accession in ("P0C2B7", "Q86TS9", "Q7JWG9", "Q54YK4"):
    entry = get(f"https://rest.uniprot.org/uniprotkb/{accession}.json").json()
    print("UniProt accession", accession, entry["organism"]["scientificName"],
          *entry.get("secondaryAccessions", []), sep="\t")
    for gene in entry.get("genes", []):
        names = [v["value"] for k in ("synonyms", "orfNames", "orderedLocusNames") for v in gene.get(k, [])]
        print("UniProt gene", accession, *(name for name in [gene.get("geneName", {}).get("value"), *names] if name), sep="\t")
    for citation in entry["references"]:
        if any(x["id"] == "11551941" for x in citation["citation"].get("citationCrossReferences", [])):
            print("UniProt experimental citation", accession, "PMID:11551941", *citation["referencePositions"], sep="\t")
