"""Report primary mapping records for human mL54, the PAINT donors and structural comparators."""

import requests


def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


base = "https://current.geneontology.org/ontology/external2go/"
for mapping, prefix in [
    ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 "),
]:
    lines = [
        line
        for line in get(base + mapping).text.splitlines()
        if line.startswith(prefix)
    ]
    assert lines, mapping
    for line in lines:
        print(line)

for accession in ("Q6P161", "P36532", "Q1PDW9", "Q9S799", "Q7SCZ3", "A0A0D3B980"):
    up = get("https://rest.uniprot.org/uniprotkb/" + accession + ".json").json()
    for gene in up.get("genes", []):
        symbols = [gene["geneName"]["value"]] if "geneName" in gene else []
        symbols += [
            g["value"]
            for key in ("orderedLocusNames", "synonyms")
            for g in gene.get(key, [])
        ]
        print(
            "UniProtKB",
            accession,
            up["primaryAccession"],
            up["organism"]["scientificName"],
            *symbols,
            sep="\t",
        )
    for ref in up.get("uniProtKBCrossReferences", []):
        if ref["database"] in ("TAIR", "SGD"):
            print("UniProtKB", accession, ref["database"], ref["id"], sep="\t")
for code, accession in [
    ("3j7y", "Q6P161"),
    ("3j9m", "Q6P161"),
    ("5ool", "Q6P161"),
    ("5oom", "Q6P161"),
    ("7qi4", "Q6P161"),
    ("6zm5", "Q6P161"),
    ("5mrc", "P36532"),
    ("6yws", "Q7SCZ3"),
    ("9evs", "A0A0D3B980"),
]:
    entries = get("https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/" + code).json()[
        code
    ]["UniProt"]
    maps = entries.get(accession, {}).get("mappings", [])
    if not maps:
        print("PDBe SIFTS", code, accession, "no mapped chain", sep="\t")
    for m in maps:
        print(
            "PDBe SIFTS",
            code,
            accession,
            m["chain_id"],
            m["unp_start"],
            m["unp_end"],
            sep="\t",
        )
