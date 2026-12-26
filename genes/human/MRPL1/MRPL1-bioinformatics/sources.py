"""Report primary mapping records for human uL1m, the PAINT donors and structural comparators."""

import requests


def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


base = "https://current.geneontology.org/ontology/external2go/"
for mapping, prefix in [
    ("interpro2go", "InterPro:IPR005879 "),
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

for accession in ("Q9BYD6", "Q8RWT4", "F4IP70", "Q9LY66", "A6QPQ5"):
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
        if ref["database"] == "TAIR":
            print("UniProtKB", accession, "TAIR", ref["id"], sep="\t")
for code, accession in [
    ("4v4v", "P0A7L0"),
    ("3j9z", "P0A7L0"),
    ("4v61", "Q9LE95"),
    ("2ftc", "A6QPQ5"),
    ("3j7y", "Q9BYD6"),
    ("7qi5", "Q9BYD6"),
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
