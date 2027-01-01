"""Print the GO Consortium mappings behind the Swiss-Prot location annotations."""
import requests

url = "https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go"
response = requests.get(url, timeout=45)
response.raise_for_status()
ids = {"SL-0039", "SL-0097", "SL-0157"}
for line in response.text.splitlines():
    if any(f":{identifier} " in line for identifier in ids):
        print(line)
