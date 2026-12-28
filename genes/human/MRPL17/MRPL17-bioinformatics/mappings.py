"""Select original GO Consortium mapping lines for the bL17 signatures."""

import requests

url = "https://current.geneontology.org/ontology/external2go/interpro2go"
response = requests.get(url, timeout=45)
response.raise_for_status()
for item in response.text.splitlines():
    if item.startswith(("InterPro:IPR000456 ", "InterPro:IPR036373 ")):
        print(item)

location = requests.get(
    "https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go", timeout=45
)
location.raise_for_status()
for item in location.text.splitlines():
    if item.startswith("UniProtKB-SubCell:SL-0173 "):
        print(item)
