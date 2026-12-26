"""Look up mL51 gene identifiers, human localization assays and deposited chain assignments."""

from xml.etree import ElementTree

import requests


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


protein = "Q4U2R6"
for code in ("3j7y", "3j9m", "5ool", "5oom", "7qi4", "6zm5"):
    api = "https://www.ebi.ac.uk/pdbe/api/"
    info = get(api + "mappings/uniprot/" + code).json()[code]["UniProt"][protein]
    molecules = get(api + "pdb/entry/molecules/" + code).json()[code]
    mappings = {(m["chain_id"], m["entity_id"]) for m in info["mappings"]}
    for chain, entity_id in sorted(mappings):
        (entity,) = [m for m in molecules if m["entity_id"] == entity_id and chain in m["in_chains"]]
        print("PDBe", code, protein, chain, entity["molecule_name"][0], sep="\t")

hpa = ElementTree.fromstring(get("https://www.proteinatlas.org/ENSG00000111639.xml").content)
entry = hpa.find("entry")
summary = entry.find("cellExpression[@technology='ICC/IF']")
print("HPA", entry.get("version"), "MRPL51", "gene-level reliability",
      summary.findtext("verification[@type='reliability']"), summary.findtext("summary"), sep="\t")
for ab in entry.findall("antibody"):
    for data in ab.findall("cellExpression[@technology='ICC/IF']//data"):
        cell = data.findtext("cellLine")
        for loc in data.findall("location"):
            print("HPA antibody", ab.get("id"), cell, loc.get("GOId"), loc.text, sep="\t")

accessions = ("Q4U2R6", "P0C2B6", "Q9VLJ9", "Q22438", "Q9CPY1", "A0A2I3T4D3",
              "A0A5G2RDX8", "H2Q5A4", "A0A8D1P1C8", "A0A087WU28", "A0A0B4J2C1")
for accession in accessions:
    entry = get(f"https://rest.uniprot.org/uniprotkb/{accession}.json").json()
    if entry["entryType"] == "Inactive":
        reason = entry["inactiveReason"]
        print("UniProt status", accession, entry["entryType"], reason["inactiveReasonType"],
              reason.get("deletedReason", ""), sep="\t")
        continue
    print("UniProt status", accession, entry["organism"]["scientificName"],
          entry["sequence"]["length"], entry["proteinExistence"], sep="\t")
    if accession in ("Q9VLJ9", "Q22438", "Q9CPY1"):
        gene = entry["genes"][0]
        names = [v["value"] for k in ("synonyms", "orfNames", "orderedLocusNames")
                 for v in gene.get(k, [])]
        ids = [r["id"] for r in entry["uniProtKBCrossReferences"] if r["database"] in ("FlyBase", "WormBase", "Ensembl", "MGI")]
        print("UniProt gene cross-references", accession, gene["geneName"]["value"],
              ",".join(names), ",".join(ids), sep="\t")

for name, prefix in (("interpro2go", "InterPro:IPR019373 "), ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 ")):
    table = get("https://current.geneontology.org/ontology/external2go/" + name).text
    lines = [line for line in table.splitlines() if line.startswith(prefix)]
    if not lines:
        raise ValueError(f"Missing source mapping for {prefix}")
    for line in lines:
        print(line)

mouse = get("https://rest.uniprot.org/uniprotkb/Q9CPY1.json").json()
for ref in mouse["uniProtKBCrossReferences"]:
    if ref["database"] == "Ensembl":
        for prop in ref.get("properties", []):
            if prop["key"] == "ProteinId":
                print("Ensembl protein", "Q9CPY1", ref["id"], prop["value"], sep="\t")

canonical = get("https://rest.uniprot.org/uniprotkb/Q4U2R6.json").json()["sequence"]["value"]
for accession in ("A0A087WU28", "A0A0B4J2C1"):
    iso = get(f"https://rest.uniprot.org/uniprotkb/{accession}.json").json()
    sequence = iso["sequence"]["value"]
    start = canonical.index(sequence)
    assert canonical.count(sequence) == 1
    print("Canonical alignment", accession, len(sequence), "Q4U2R6", start + 1, start + len(sequence), sep="\t")

for pdb, acc in (("3j6b", "Q06090"), ("7qi4", "Q8TAE8")):
    api = "https://www.ebi.ac.uk/pdbe/api/"
    mappings = get(api + "mappings/uniprot/" + pdb).json()[pdb]["UniProt"]
    uniprot = get(f"https://rest.uniprot.org/uniprotkb/{acc}.json").json()
    names = uniprot["genes"][0]["geneName"]["value"]
    entities = get(api + "pdb/entry/molecules/" + pdb).json()[pdb]
    for chain, ident in sorted({(m["chain_id"], m["entity_id"]) for m in mappings[acc]["mappings"]}):
        entity, = [e for e in entities if e["entity_id"] == ident and chain in e["in_chains"]]
        print("Nomenclature", pdb, acc, names, chain, entity["molecule_name"][0], sep="\t")
