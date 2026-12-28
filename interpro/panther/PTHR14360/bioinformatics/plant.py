"""Report the experimental mass-spectrometry entries in SUBA5 for two Arabidopsis proteins."""
import requests
from bs4 import BeautifulSoup

for locus, accession in [("AT2G16460", "Q9SIV6"), ("AT3G51090", "Q94F04")]:
    response = requests.get("https://suba.live/factsheet/" + locus + ".1.html", timeout=45)
    response.raise_for_status()
    html = BeautifulSoup(response.content, "html.parser")
    observations = html.select("ul.msms.exp li")
    if not observations:
        raise ValueError(f"No mass-spectrometry observations for {locus}")
    for item in observations:
        link = item.find("a")
        text = " ".join(item.get_text(" ", strip=True).split())
        print(locus, accession, "SUBA5 MS/MS", "PMID:"+link.get_text(strip=True),
              text.rsplit("): ", 1)[-1], sep="\t")
