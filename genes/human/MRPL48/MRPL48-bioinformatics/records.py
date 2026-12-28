"""Look up mL48 gene identifiers, human localization assays and deposited chain assignments."""

from xml.etree import ElementTree

import requests


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


protein = "Q96GC5"
for code in ("3j7y", "3j9m", "5ool", "5oom", "7qi4", "6zm5"):
    api = "https://www.ebi.ac.uk/pdbe/api/"
    info = get(api + "mappings/uniprot/" + code).json()[code]["UniProt"][protein]
    molecules = get(api + "pdb/entry/molecules/" + code).json()[code]
    mappings = {(m["chain_id"], m["entity_id"]) for m in info["mappings"]}
    for chain, entity_id in sorted(mappings):
        (entity,) = [m for m in molecules if m["entity_id"] == entity_id and chain in m["in_chains"]]
        print("PDBe", code, protein, chain, entity["molecule_name"][0], sep="\t")

hpa = ElementTree.fromstring(get("https://www.proteinatlas.org/ENSG00000175581.xml").content)
entry = hpa.find("entry")
summary = entry.find("cellExpression[@technology='ICC/IF']")
print("HPA", entry.get("version"), "MRPL48", "gene-level reliability",
      summary.findtext("verification[@type='reliability']"), summary.findtext("summary"), sep="\t")
for ab in entry.findall("antibody"):
    for data in ab.findall("cellExpression[@technology='ICC/IF']//data"):
        cell = data.findtext("cellLine")
        for loc in data.findall("location"):
            print("HPA antibody", ab.get("id"), cell, loc.get("GOId"), loc.text, sep="\t")

accessions = ("Q96GC5", "Q2YDI5", "Q9VQ35", "A0A5F8AC81", "A0A8I3RRS8",
              "A0A8I3S5U4", "A0A8I5ZP62", "F7FL93", "A0A8I3N609", "D3ZDX7")
for accession in accessions:
    entry = get(f"https://rest.uniprot.org/uniprotkb/{accession}.json").json()
    if entry["entryType"] == "Inactive":
        reason = entry["inactiveReason"]
        print("UniProt status", accession, entry["entryType"], reason["inactiveReasonType"],
              reason.get("deletedReason", ""), sep="\t")
        continue
    print("UniProt status", accession, entry["organism"]["scientificName"],
          entry["sequence"]["length"], entry["proteinExistence"], sep="\t")
    if accession == "Q9VQ35":
        gene = entry["genes"][0]
        names = [v["value"] for k in ("synonyms", "orfNames", "orderedLocusNames")
                 for v in gene.get(k, [])]
        ids = [r["id"] for r in entry["uniProtKBCrossReferences"] if r["database"] == "FlyBase"]
        print("FlyBase cross-reference", accession, gene["geneName"]["value"],
              ",".join(names), ",".join(ids), sep="\t")
