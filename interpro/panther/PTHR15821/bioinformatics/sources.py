"""Retrieve MN1's InterPro and subcellular location mappings and curated records."""
import requests


def get(url):
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response


for resource, prefix in (("interpro2go", "InterPro:IPR037644 "),
                         ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0191 ")):
    text = get("https://current.geneontology.org/ontology/external2go/" + resource).text
    for line in text.splitlines():
        if line.startswith(prefix):
            print(line)

for accession in ("Q10571", "D3YWE6", "A0A9J7LXY3", "F1RC69", "B8JKI7"):
    data = get(f"https://rest.uniprot.org/uniprotkb/{accession}.json").json()
    if "inactiveReason" in data:
        print(accession, data["inactiveReason"]["inactiveReasonType"], sep="\t")
        continue
    genes = [g["geneName"]["value"] for g in data.get("genes", []) if "geneName" in g]
    families = [r["id"] for r in data["uniProtKBCrossReferences"] if r["database"] == "PANTHER"]
    print(accession, data["organism"]["scientificName"], ",".join(genes), ",".join(families), sep="\t")
    if accession == "Q10571":
        for comment in data["comments"]:
            if comment["commentType"] == "SUBUNIT":
                for item in comment["texts"]:
                    print(accession, "SUBUNIT", item["value"], sep="\t")
