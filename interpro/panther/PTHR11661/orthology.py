"""Resolve the human RPL12–mouse Rpl12 orthology used by Ensembl Compara."""

import requests

url = "https://rest.ensembl.org/homology/symbol/homo_sapiens/RPL12"
response = requests.get(
    url,
    params={
        "target_species": "mus_musculus",
        "type": "orthologues",
        "sequence": "none",
        "content-type": "application/json",
    },
    timeout=35,
)
response.raise_for_status()
for gene in response.json()["data"]:
    for homology in gene["homologies"]:
        src, dst = homology["source"], homology["target"]
        print(
            src["species"],
            src["id"],
            src["protein_id"],
            homology["type"],
            dst["species"],
            dst["id"],
            dst["protein_id"],
            sep="\t",
        )
