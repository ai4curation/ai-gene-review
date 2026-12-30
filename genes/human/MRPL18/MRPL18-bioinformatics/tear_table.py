"""Extract the human MRPL18 row from the primary tear-proteomics article's Table II."""

import requests
from xml.etree import ElementTree

url = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3583517/fullTextXML"
response = requests.get(url, timeout=40)
response.raise_for_status()
article = ElementTree.fromstring(response.content)
(table,) = [t for t in article.iter("table-wrap") if t.findtext("label") == "Table II"]
for tr in table.iter("tr"):
    cells = [
        " ".join("".join(c.itertext()).split()) for c in tr if c.tag in ("td", "th")
    ]
    if "RM18_HUMAN" in cells:
        print("PMID:22664934 Table II", *cells, sep="\t")
        break
else:
    raise ValueError("RM18_HUMAN absent from Table II")
