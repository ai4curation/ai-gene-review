"""Report primary mapping records for human mL41, the PAINT donors and structural comparators."""

import requests


def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


base = "https://current.geneontology.org/ontology/external2go/"
for mapping, prefix in [
    ("interpro2go", "InterPro:IPR019189 "),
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

for accession in ("Q8IXM3", "P36526", "P12687", "Q9LUJ9", "A0A2G2YQ54", "A0A1S3XV12"):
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
    ("3j7y", "Q8IXM3"),
    ("3j9m", "Q8IXM3"),
    ("5ool", "Q8IXM3"),
    ("5oom", "Q8IXM3"),
    ("7qi4", "Q8IXM3"),
    ("6zm5", "Q8IXM3"),
    ("6zsa", "Q8IXM3"),
    ("7qi4", "Q96A35"),
    ("6zm5", "Q96A35"),
    ("5oom", "Q96A35"),
    ("6xyw", "Q9LUJ9"),
    ("3j6b", "P36526"),
    ("3j6b", "P12687"),
]:
    title = get("https://www.ebi.ac.uk/pdbe/api/pdb/entry/summary/" + code).json()[
        code
    ][0]["title"]
    print("PDBe title", code, title, sep="\t")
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
