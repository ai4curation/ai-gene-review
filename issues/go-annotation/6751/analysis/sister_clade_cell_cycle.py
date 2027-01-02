"""Experimental cell-cycle annotations on each side of the duplication below PTN008613667.

A move of the GO:0000086 IBD to the seeds' clade would be wrong if a member of the
sister clade had experimental evidence for the G2/M transition, so this asks QuickGO for
every experimental annotation to the cell cycle (GO:0007049) or its regulation
(GO:0051726), descendants included, for all leaves in node_branches.tsv.

Usage (from the repository root), after node_branches.py:
    uv run python issues/go-annotation/6751/analysis/sister_clade_cell_cycle.py
"""

import csv
import json
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
API = "https://www.ebi.ac.uk/QuickGO/services"
OUT = Path(__file__).with_suffix(".tsv")


def get(path: str, **params: str) -> dict:
    """One QuickGO GET request."""
    request = urllib.request.Request(
        f"{API}/{path}?{urllib.parse.urlencode(params)}", headers={"Accept": "application/json"}
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def main() -> None:
    """Write one row per experimental cell-cycle annotation."""
    with (HERE / "node_branches.tsv").open() as handle:
        branch = {r["accession"]: r["branch"] for r in csv.DictReader(handle, delimiter="\t")}
    accessions = sorted(branch)
    hits = []
    for start in range(0, len(accessions), 50):
        page = get(
            "annotation/search",
            geneProductId=",".join(accessions[start : start + 50]),
            goId="GO:0007049,GO:0051726",
            goUsage="descendants",
            evidenceCode="ECO:0000269",
            evidenceCodeUsage="descendants",
            limit="200",
        )
        assert page["numberOfHits"] == len(page["results"]), "results are paged"
        hits += page["results"]
    terms = sorted({h["goId"] for h in hits})
    names = {t["id"]: t["name"] for t in get("ontology/go/terms/" + ",".join(terms))["results"]}
    rows = sorted(
        {
            (branch[acc], h["symbol"], acc, h["qualifier"], h["goId"], names[h["goId"]],
             h["goEvidence"], h["reference"])
            for h in hits
            for acc in [h["geneProductId"].removeprefix("UniProtKB:").split("-")[0].split(":")[0]]
        }
    )
    with OUT.open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["branch", "symbol", "accession", "qualifier", "go_id", "go_name", "evidence", "reference"])
        writer.writerows(rows)


if __name__ == "__main__":
    main()
