"""Report primary mapping records for human bL32m, the PAINT donors and structural comparators."""

import requests


def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


base = "https://current.geneontology.org/ontology/external2go/"
for mapping, prefix in [
    ("interpro2go", "InterPro:IPR002677 "),
    ("interpro2go", "InterPro:IPR011332 "),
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

for accession in ("Q9BYC8", "P25348", "Q944L5", "Q5Q0D8", "P49228"):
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
    ("3j7y", "Q9BYC8"),
    ("3j9m", "Q9BYC8"),
    ("7qi4", "Q9BYC8"),
    ("5ool", "Q9BYC8"),
    ("5oom", "Q9BYC8"),
    ("6zm5", "Q9BYC8"),
    ("6xyw", "Q944L5"),
    ("6xyw", "Q5Q0D8"),
    ("1j5a", "P49228"),
    ("5mrc", "P25348"),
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

paths = get(
    "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0005762/paths/GO:0005759?relations=part_of"
).json()["results"]
for path in paths:
    print(
        "QuickGO",
        *(f"{e['child']} {e['relationship']} {e['parent']}" for e in path),
        sep="\t",
    )
