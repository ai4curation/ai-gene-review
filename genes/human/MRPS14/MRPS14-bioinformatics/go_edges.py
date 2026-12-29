"""Report the two direct part_of edges from the small mitoribosomal subunit to matrix."""

import requests


for child, parent in (("GO:0005763", "GO:0005761"), ("GO:0005761", "GO:0005759")):
    response = requests.get(
        "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/" + parent,
        headers={"Accept": "application/json"},
        timeout=30,
    )
    response.raise_for_status()
    (term,) = response.json()["results"]
    (edge,) = (row for row in term["children"] if row == {"id": child, "relation": "part_of"})
    print(child, edge["relation"], term["id"], term["name"], sep="\t")
