"""Retrieve the source mappings behind the MRPL47 InterPro and UniProt location annotations."""

import requests

sources = {
    "interpro2go": {"InterPro:IPR010729"},
    "uniprotkb_sl2go": {"UniProtKB-SubCell:SL-0173"},
}
for filename, accessions in sources.items():
    request = requests.get(
        "https://current.geneontology.org/ontology/external2go/" + filename, timeout=60
    )
    request.raise_for_status()
    for line in request.text.splitlines():
        if line and line.split()[0] in accessions:
            print(line)

# Use only part_of edges when checking whether 39S membership entails matrix location.
child = "GO:0005762"
ancestor = "GO:0005759"
url = f"https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/{child}/paths/{ancestor}"
response = requests.get(url, params={"relations": "part_of"}, headers={"Accept": "application/json"}, timeout=40)
response.raise_for_status()
for path in response.json()["results"]:
    if not path or path[0]["child"] != child or path[-1]["parent"] != ancestor:
        raise ValueError(f"Incomplete path from {child} to {ancestor}: {path}")
    steps = [path[0]["child"]]
    for edge in path:
        if edge["child"] != steps[-1] or edge["relationship"] != "part_of":
            raise ValueError(f"Unexpected edge: {edge}")
        steps.extend((edge["relationship"], edge["parent"]))
    print("QuickGO", " ".join(steps), response.url, sep="\t")
