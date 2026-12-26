"""Map representative bL17 sequences to experimentally deposited ribosomes."""

import requests

api = "https://www.ebi.ac.uk/pdbe/api/"
uniprot = "https://rest.uniprot.org/uniprotkb/"
with requests.Session() as session:

    def get(url):
        response = session.get(url, timeout=60)
        response.raise_for_status()
        return response.json()

    for acc, code in (
        ("Q8LD39", "6xyw"),
        ("P22353", "3j6b"),
        ("Q57YI7", "6hix"),
        ("P0AG44", "4ybb"),
    ):
        record = get(uniprot + acc + ".json")
        particle = get(api + "pdb/entry/summary/" + code)[code][0]
        molecules = {
            str(m["entity_id"]): m
            for m in get(api + "pdb/entry/molecules/" + code)[code]
        }
        matches = get(api + "mappings/uniprot/" + code)[code]["UniProt"][acc][
            "mappings"
        ]
        for entity, chain in sorted(
            {(str(m["entity_id"]), m["chain_id"]) for m in matches}
        ):
            mol = molecules[entity]
            assert (
                chain in mol["in_chains"] and mol["molecule_type"] == "polypeptide(L)"
            )
            print(
                code,
                particle["title"],
                acc,
                record["organism"]["scientificName"],
                entity,
                chain,
                mol["molecule_name"][0],
                sep="\t",
            )
    record = get(uniprot + "Q9M385.json")
    gene = record["genes"][0]
    print(
        record["primaryAccession"],
        record["organism"]["scientificName"],
        gene["geneName"]["value"],
        gene["orderedLocusNames"][0]["value"],
        sep="\t",
    )
