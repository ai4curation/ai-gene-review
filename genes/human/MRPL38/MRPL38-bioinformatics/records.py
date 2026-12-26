"""Identify mL38 chains in human structures and retrieve GO source mappings."""

import requests


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


protein = "Q96DV4"
for code in ("3j7y", "3j9m", "5ool", "5oom"):
    api = "https://www.ebi.ac.uk/pdbe/api/"
    info = get(api + "mappings/uniprot/" + code).json()[code]["UniProt"].get(protein)
    if info is None:
        print("PDBe", code, protein, "absent from SIFTS UniProt mappings", sep="\t")
        continue
    molecules = get(api + "pdb/entry/molecules/" + code).json()[code]
    mappings = {(m["chain_id"], m["entity_id"]) for m in info["mappings"]}
    for chain, entity_id in sorted(mappings):
        (entity,) = [
            m
            for m in molecules
            if m["entity_id"] == entity_id and chain in m["in_chains"]
        ]
        print("PDBe", code, protein, chain, entity["molecule_name"][0], sep="\t")

from xml.etree import ElementTree

mapping = get(
    "https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go"
).text
for sl in ("SL-0173", "SL-0086", "SL-0243"):
    print(
        next(
            line
            for line in mapping.splitlines()
            if line.startswith("UniProtKB-SubCell:" + sl + " ")
        )
    )
entry = ElementTree.fromstring(
    get("https://www.proteinatlas.org/ENSG00000204316.xml").content
)
assert entry.findtext("entry/name") == "MRPL38"
for expr in entry.findall("./entry/cellExpression"):
    rel = expr.find("verification")
    if rel is not None:
        print("HPA IF", "gene-level reliability", rel.text, sep="\t")
for antibody in entry.findall("./entry/antibody"):
    for data in antibody.findall("./cellExpression/subAssay/data"):
        print(
            "HPA IF",
            antibody.get("id"),
            data.findtext("cellLine"),
            *[loc.text for loc in data.findall("location")],
            sep="\t",
        )
seqs = []
for protein_id in (protein, protein + "-2"):
    seqs.append(
        "".join(
            get(
                f"https://rest.uniprot.org/uniprotkb/{protein_id}.fasta"
            ).text.splitlines()[1:]
        )
    )
assert seqs[0][184:] == seqs[1]
print(
    "UniProt",
    protein,
    protein + "-2",
    "canonical residues 1-184 absent",
    len(seqs[0]),
    len(seqs[1]),
    sep="\t",
)

rec = get(f"https://rest.uniprot.org/uniprotkb/{protein}.json").json()
ids = {row["id"] for row in rec["uniProtKBCrossReferences"]}
taxa = set(rec["organism"]["lineage"]) | {rec["organism"]["scientificName"]}
rule = get("https://rest.uniprot.org/arba/ARBA00028608.json").json()
matches = 0
for group in rule["mainRule"]["conditionSets"]:
    conditions = group["conditions"]
    if any(
        c.get("isNegative")
        or c["type"] not in {"taxon", "PANTHER id", "InterPro id", "FunFam id"}
        for c in conditions
    ):
        continue
    if all(
        any(
            v["value"] in (taxa if c["type"] == "taxon" else ids)
            for v in c["conditionValues"]
        )
        for c in conditions
    ):
        print(
            "ARBA00028608",
            protein,
            "matched conditions",
            *[",".join(v["value"] for v in c["conditionValues"]) for c in conditions],
            sep="\t",
        )
        matches += 1
if not matches:
    print(
        "ARBA00028608",
        protein,
        "no match in all-positive taxon/PANTHER/InterPro/FunFam condition sets",
        sep="\t",
    )
