"""Extract the mappings, domain descriptions and structure identifiers for mL49."""

import csv
from io import StringIO

import requests
from bs4 import BeautifulSoup


def get(url, **params):
    response = requests.get(url, params=params, timeout=45)
    response.raise_for_status()
    return response


mapping_base = "https://current.geneontology.org/ontology/external2go/"
for resource, prefix in (
    ("interpro2go", "InterPro:IPR007740 "),
    ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 "),
):
    lines = [
        line
        for line in get(mapping_base + resource).text.splitlines()
        if line.startswith(prefix)
    ]
    assert lines, resource
    print(*lines, sep="\n")

entry_base = "https://www.ebi.ac.uk/interpro/api/entry/"
for database, identifier in (("interpro", "IPR007740"), ("pfam", "PF05046")):
    meta = get(f"{entry_base}{database}/{identifier}/").json()["metadata"]
    print("Entry name", identifier, meta["name"]["name"], sep="\t")
    for description in meta.get("description") or []:
        plain = BeautifulSoup(description["text"], "html.parser").get_text(
            " ", strip=True
        )
        if "IMG2" in plain or "mL49" in plain:
            print("Entry description", identifier, " ".join(plain.split()), sep="\t")

uniprot = "https://rest.uniprot.org/uniprotkb/"
for accession in ("Q13405", "P25642", "Q7S518"):
    protein = get(uniprot + accession + ".json").json()
    print(
        "UniProt",
        accession,
        protein["organism"]["scientificName"],
        protein["genes"][0]["geneName"]["value"],
        sep="\t",
    )
    for ref in protein["uniProtKBCrossReferences"]:
        if ref["database"] in ("SGD", "InterPro", "Pfam") and ref["id"] in (
            "S000000667",
            "IPR007740",
            "PF05046",
        ):
            print(
                "UniProt cross-reference",
                accession,
                ref["database"],
                ref["id"],
                sep="\t",
            )

for accession in ("B5YMK6", "A0C028", "A0D9Q6", "A0A143ZZH9", "A0A5K1K9F4"):
    response = get(
        uniprot + "search",
        query="accession:" + accession,
        format="tsv",
        fields="accession,organism_name,xref_interpro,xref_pdb,cc_subcellular_location",
    )
    (row,) = list(csv.reader(StringIO(response.text), delimiter="\t"))[1:]
    assert row[0] == accession
    print("Unseeded branch", *row, sep="\t")

api = "https://www.ebi.ac.uk/pdbe/api/"
for code, accession in (
    ("3j7y", "Q13405"),
    ("3j9m", "Q13405"),
    ("5ool", "Q13405"),
    ("5oom", "Q13405"),
    ("7qi4", "Q13405"),
    ("6zm5", "Q13405"),
    ("3j6b", "P25642"),
    ("6ywe", "Q7S518"),
):
    maps = get(api + "mappings/uniprot/" + code).json()[code]["UniProt"][accession][
        "mappings"
    ]
    molecules = get(api + "pdb/entry/molecules/" + code).json()[code]
    for mapping in maps:
        entity = str(mapping["entity_id"])
        (mol,) = [item for item in molecules if str(item["entity_id"]) == entity]
        print(
            "PDBe SIFTS",
            code,
            accession,
            mapping["chain_id"],
            mol["molecule_name"][0],
            mapping["unp_start"],
            mapping["unp_end"],
            sep="\t",
        )
    if code == "6ywe":
        (other,) = [
            m
            for m in molecules
            if "N" in m["in_chains"] and m["molecule_type"].startswith("polypeptide")
        ]
        print("PDBe molecule", code, "N", other["molecule_name"][0], sep="\t")
