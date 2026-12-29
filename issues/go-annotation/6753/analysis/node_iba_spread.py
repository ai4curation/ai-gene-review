"""How far the two PTN001285482 IBDs have propagated, by taxon group.

Usage: uv run python issues/go-annotation/6753/analysis/node_iba_spread.py > .../node_iba_spread.tsv
Counts QuickGO annotation rows whose WITH/FROM carries PANTHER:PTN001285482, for each of
the node's two asserted terms, over the whole tree and over four taxon groups. Needs
network; the committed TSV records what the query returned on the date in its header.
"""
from datetime import date, timezone, datetime

import requests

TERMS = {"GO:0051999": "mannosyl-inositol phosphorylceramide biosynthetic process",
         "GO:0000030": "mannosyltransferase activity"}
GROUPS = {"all": None, "Bacteria": 2, "Archaea": 2157, "Eukaryota": 2759, "Fungi": 4751}


def hits(term: str, taxon: int | None) -> int:
    params = {"withFrom": "PANTHER:PTN001285482", "goId": term, "goUsage": "exact", "limit": 1}
    if taxon is not None:
        params |= {"taxonId": taxon, "taxonUsage": "descendants"}
    response = requests.get(
        "https://www.ebi.ac.uk/QuickGO/services/annotation/search",
        params=params, headers={"Accept": "application/json"}, timeout=60,
    )
    response.raise_for_status()
    return int(response.json()["numberOfHits"])


print(f"# QuickGO annotation rows with PANTHER:PTN001285482 in WITH/FROM, queried {date.today()}")
print("term\tterm_label\ttaxon_group\trows")
for term, label in TERMS.items():
    for group, taxon in GROUPS.items():
        print(term, label, group, hits(term, taxon), sep="\t")
