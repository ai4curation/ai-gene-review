"""Report primary mapping records for human uL11m and uL11."""

import requests


def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


base = "https://current.geneontology.org/ontology/external2go/"
for mapping, prefix in [
    ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 "),
    ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0086 "),
    *[
        ("interpro2go", "InterPro:" + ipr + " ")
        for ipr in ("IPR000911", "IPR006519", "IPR020783", "IPR020785")
    ],
]:
    lines = [
        line
        for line in get(base + mapping).text.splitlines()
        if line.startswith(prefix)
    ]
    assert lines, mapping
    for line in lines:
        print(line)

for code, accession in [
    ("3j7y", "Q9Y3B7"),
    ("3j9m", "Q9Y3B7"),
    ("5ool", "Q9Y3B7"),
    ("5oom", "Q9Y3B7"),
    ("7qi4", "Q9Y3B7"),
    ("6zm5", "Q9Y3B7"),
    ("4v6x", "P30050"),
    ("4ug0", "P30050"),
    ("8yoo", "P30050"),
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
