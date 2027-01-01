"""PomBase single-deletion phenotypes of ppk24 beside the G2/M kinases cdr1 and cdr2.

Reads a local copy of PomBase's phenotype file (PHAF) and names the FYPO terms from OLS.

Usage (from the repository root):
    curl -LO https://www.pombase.org/data/annotations/Phenotype_annotations/phenotype_annotations.pombase.phaf.gz
    uv run python issues/go-annotation/6751/analysis/deletion_phenotypes.py phenotype_annotations.pombase.phaf.gz
"""

import csv
import gzip
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

GENES = {"SPBC21.07c": "ppk24", "SPAC644.06c": "cdr1", "SPAC57A10.02": "cdr2"}
#: Conditions-only growth screen with hundreds of drug phenotypes; not about the cell cycle.
SKIP = {"PMID:37787768"}
OUT = Path(__file__).with_suffix(".tsv")


def label(term: str) -> str:
    """The FYPO term's name in OLS."""
    query = urllib.parse.urlencode({"obo_id": term})
    url = f"https://www.ebi.ac.uk/ols4/api/ontologies/fypo/terms?{query}"
    with urllib.request.urlopen(url, timeout=60) as response:
        return json.load(response)["_embedded"]["terms"][0]["label"]


def main(phaf: str) -> None:
    """Write one row per gene, phenotype and paper."""
    rows = set()
    with gzip.open(phaf, "rt") as handle:
        for rec in csv.reader(handle, delimiter="\t"):
            if len(rec) < 18 or rec[1] not in GENES or rec[3] != "deletion" or rec[17] in SKIP:
                continue
            rows.add((GENES[rec[1]], rec[1], rec[2], rec[17]))
    names = {term: label(term) for term in sorted({r[2] for r in rows})}
    with OUT.open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["gene", "systematic_id", "fypo_id", "fypo_name", "reference"])
        for gene, sysid, term, ref in sorted(rows):
            writer.writerow([gene, sysid, term, names[term], ref])


if __name__ == "__main__":
    main(sys.argv[1])
