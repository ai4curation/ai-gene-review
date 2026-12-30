import csv
from io import StringIO
import requests

gene = "Q16540"
url = (
    "https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/identifier:"
    + gene
)
response = requests.get(
    url, params={"format": "tab25", "firstResult": 0, "maxResults": 1000}, timeout=40
)
response.raise_for_status()
wanted = {
    "Q8ND90": "25416956",
    "A8MQ03": "32296183",
    "Q07627": "32296183",
    "Q9BYR6": "32296183",
}
hits = set()
for parts in csv.reader(
    StringIO(response.text), delimiter="\t", quoting=csv.QUOTE_NONE
):
    if len(parts) < 14:
        continue
    pair = {parts[0].split(":")[-1], parts[1].split(":")[-1]}
    for partner, pmid in wanted.items():
        if pair == {gene, partner} and "pubmed:" + pmid in parts[8].split("|"):
            print(gene, partner, pmid, parts[6], parts[13], sep="\t")
            hits.add(partner)
assert hits == set(wanted), (hits, wanted)
