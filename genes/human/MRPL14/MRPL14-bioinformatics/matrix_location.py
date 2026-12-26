"""Retrieve the part_of path from the mitochondrial 39S subunit to the matrix."""

import requests

url = "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0005762/paths/GO:0005759"
response = requests.get(url, params={"relations": "part_of"}, timeout=30)
response.raise_for_status()
paths = response.json()["results"]
if not paths:
    raise ValueError("QuickGO returned no part_of path")
for path in paths:
    print(
        "QuickGO",
        *(f"{edge['child']} {edge['relationship']} {edge['parent']}" for edge in path),
        sep="\t",
    )
