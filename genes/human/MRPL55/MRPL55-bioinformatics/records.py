"""Identify mL55 chains in human structures and retrieve GO source mappings."""

import requests


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


protein = "Q7Z7F7"
for code in ("3j7y", "3j9m", "5ool", "5oom", "7qi4", "6zm5"):
    api = "https://www.ebi.ac.uk/pdbe/api/"
    info = get(api + "mappings/uniprot/" + code).json()[code]["UniProt"].get(protein)
    if info is None:
        print("PDBe", code, protein, "absent from SIFTS UniProt mappings", sep="\t")
        continue
    molecules = get(api + "pdb/entry/molecules/" + code).json()[code]
    mappings = {(m["chain_id"], m["entity_id"]) for m in info["mappings"]}
    for chain, entity_id in sorted(mappings):
        (entity,) = [m for m in molecules if m["entity_id"] == entity_id and chain in m["in_chains"]]
        print("PDBe", code, protein, chain, entity["molecule_name"][0], sep="\t")

for name, prefix in (("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 "),
                     ("interpro2go", "InterPro:IPR018615 ")):
    table = get("https://current.geneontology.org/ontology/external2go/" + name).text
    lines = [line for line in table.splitlines() if line.startswith(prefix)]
    if not lines:
        raise ValueError(f"Missing source mapping for {prefix}")
    for line in lines:
        print(line)


for accession in ("P0C2B8", "Q9VE04", "A7RNQ0"):
    rec = get(f"https://rest.uniprot.org/uniprotkb/{accession}.json").json()
    names = rec.get("genes", [])
    genes = [value["value"] for group in names for name, values in group.items()
             for value in (values if isinstance(values, list) else [values])]
    print("UniProt gene", accession, rec["organism"]["scientificName"], *genes, sep="\t")
    if accession == "P0C2B8":
        for ref in rec["references"]:
            if any(db["id"] == "11551941" for db in ref["citation"].get("citationCrossReferences", [])):
                print("UniProt experimental citation", accession, "PMID:11551941", *ref["referencePositions"], sep="\t")
    if accession == "A7RNQ0":
        print("UniProt family signatures", accession,
              *(db["id"] for db in rec["uniProtKBCrossReferences"] if db["database"] in ("InterPro", "Pfam")),
              sep="\t")

h = get("https://rest.uniprot.org/uniprotkb/Q7Z7F7.fasta").text
v = get("https://rest.uniprot.org/uniprotkb/Q7Z7F7-2.fasta").text
canonical = "".join(h.splitlines()[1:])
variant = "".join(v.splitlines()[1:])
assert canonical[:9] == variant[:9] and canonical[9:] == variant[45:]
print("UniProt isoforms", len(canonical), len(variant), "insertion after residue 9",
      variant[9:45], "canonical 34–128 equals isoform 2 residues 70–164", sep="\t")
