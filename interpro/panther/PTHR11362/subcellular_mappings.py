"""Extract the Swiss-Prot localization mappings used by human PEBP1 and PEBP4."""

import requests

url = "https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go"
response = requests.get(url, timeout=45)
response.raise_for_status()
for location in ("SL-0086", "SL-0243"):
    prefix = f"UniProtKB-SubCell:{location} "
    line, = [s for s in response.text.splitlines() if s.startswith(prefix)]
    print(line)
