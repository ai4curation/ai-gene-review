"""Split the leaves below PTN008613667 by branch and mark the seeds and IBA recipients.

Reads the PANTHER 19.0 release database (`just fetch-panther-release`) and queries
QuickGO for the GO:0000086 IBA rows that cite the node.

Usage (from the repository root):
    uv run python issues/go-annotation/6751/analysis/node_branches.py
"""

import csv
import json
import urllib.request
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease

NODE = "PTN008613667"
SEED_CLADE = "PTN008613668"
SEEDS = {"P34244", "Q8IWQ3", "Q8TDC3"}
URL = (
    "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
    f"?withFrom=PANTHER:{NODE}&goId=GO:0000086&goUsage=exact&limit=200"
)
OUT = Path(__file__).with_suffix(".tsv")


def recipients() -> dict[str, str]:
    """UniProt accession -> symbol for every product receiving the IBA from the node."""
    request = urllib.request.Request(URL, headers={"Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=60) as response:
        page = json.load(response)
    assert page["numberOfHits"] == len(page["results"]), "results are paged"
    return {r["geneProductId"].removeprefix("UniProtKB:"): r["symbol"] for r in page["results"]}


def main() -> None:
    """Write one row per leaf and print the counts per branch."""
    release = PantherRelease(DEFAULT_DB)
    located = release.locate_node(NODE)
    assert located is not None
    family, node = located
    tree = release.tree(family)
    assert tree is not None
    seed_clade = tree.an_of[SEED_CLADE]
    iba = recipients()
    rows = []
    for an in tree.leaves_below(node):
        leaf = tree.leaf(an)
        path = tree.path(node, an)
        if seed_clade in path:
            branch = "seed_clade"
        elif tree.an_of["PTN009091695"] in path:
            branch = "sister_paralog_clade"
        else:
            branch = "outside_duplication"
        acc = leaf.accession
        rows.append(
            [branch, tree.ptn_of[an], leaf.organism, acc, iba.get(acc, ""),
             tree.subfamily_of[an], acc in SEEDS, acc in iba]
        )
    with OUT.open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["branch", "leaf", "organism", "accession", "symbol", "subfamily", "seed", "has_iba"])
        writer.writerows(rows)
    print(family, "leaves", len(rows), "IBA products", len(iba))
    print("leaves", Counter(r[0] for r in rows))
    print("with IBA", Counter(r[0] for r in rows if r[7]))
    print("seeds", Counter(r[0] for r in rows if r[6]))
    print("IBA products that are not leaves", sorted(set(iba) - {r[3] for r in rows}))


if __name__ == "__main__":
    main()
