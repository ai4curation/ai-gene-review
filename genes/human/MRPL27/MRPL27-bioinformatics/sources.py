"""Report primary mapping records for human bL27m, the PAINT donors and structural comparators."""

import requests


def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


base = "https://current.geneontology.org/ontology/external2go/"
for mapping, prefix in [
    ("interpro2go", "InterPro:IPR001684 "),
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

for accession in (
    "Q9P0M9",
    "P12687",
    "P0A7L8",
    "Q9ZVX0",
    "Q94AC6",
    "Q9FLN4",
    "A0A2K3E880",
    "A8INR7",
    "O67650",
):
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
    ("3j7y", "Q9P0M9"),
    ("3j9m", "Q9P0M9"),
    ("5ool", "Q9P0M9"),
    ("5oom", "Q9P0M9"),
    ("7qi4", "Q9P0M9"),
    ("6zm5", "Q9P0M9"),
    ("6zsa", "Q9P0M9"),
    ("6xyw", "Q9ZVX0"),
    ("6xyw", "Q94AC6"),
    ("7pkt", "A0A2K3E880"),
    ("9tvu", "A8INR7"),
    ("4ybb", "P0A7L8"),
    ("5mrc", "P12687"),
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

paths = get(
    "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0005762/paths/GO:0005759?relations=part_of"
).json()["results"]
for path in paths:
    print(
        "QuickGO",
        *(f"{e['child']} {e['relationship']} {e['parent']}" for e in path),
        sep="\t",
    )

# This prints the rule inputs matched by Q9P0M9, independently of any GO output.
up = get("https://rest.uniprot.org/uniprotkb/Q9P0M9.json").json()
families = {
    x["id"] for x in up["uniProtKBCrossReferences"] if x["database"] == "FunFam"
}
rule = get("https://rest.uniprot.org/arba/ARBA00028608.json").json()
matches = []
for conditions in rule["mainRule"]["conditionSets"]:
    positive = [c for c in conditions["conditions"] if not c["isNegative"]]
    if len(positive) != len(conditions["conditions"]):
        continue
    for fam in families:
        if any(
            c["type"] == "FunFam id"
            and any(v["value"] == fam for v in c["conditionValues"])
            for c in positive
        ):
            fields = [
                c["type"] + "=" + ",".join(v["value"] for v in c["conditionValues"])
                for c in positive
            ]
            matches.append((fam, *fields))
assert matches
for match in matches:
    print("ARBA00028608", "Q9P0M9", *match, sep="\t")
