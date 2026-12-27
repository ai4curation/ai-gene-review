"""Report the GO paths used to derive three transport processes and broader parent terms."""
import requests

endpoint = "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms"
pairs = [
    ("GO:0005254", "GO:1902476"), ("GO:0015111", "GO:0015705"),
    ("GO:0062054", "GO:1903424"), ("GO:0005254", "GO:0022857"),
    ("GO:1902476", "GO:0055085"), ("GO:0005764", "GO:0005773"),
    ("GO:0005765", "GO:0016020"),
]
for child, parent in pairs:
    response = requests.get(f"{endpoint}/{child}/paths/{parent}",
                            params={"relations": "is_a,part_of"},
                            headers={"Accept": "application/json"}, timeout=30)
    response.raise_for_status()
    paths = response.json()["results"]
    shortest = min(paths, key=len)
    edges = [f"{e['child']} {e['relationship']} {e['parent']}" for e in shortest]
    print(child, parent, " | ".join(edges), sep="\t")
