"""List the kinase, ATPase and t6A annotations of every PTHR12209 leaf from QuickGO.

The Pyrococcus abyssi, M. jannaschii and S. solfataricus Bud32 proteins are queried too
because they have been assayed, although only tree leaves can seed a PAINT node; the
`in_tree` column says which are leaves.

    python issues/go-annotation/6747/analysis/family_annotations.py > issues/go-annotation/6747/analysis/family_annotations.tsv
"""
import sqlite3

import requests

DB = "file:.cache/panther_release/PANTHER19.0.sqlite?mode=ro&immutable=1"
URL = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
TERMS = ["GO:0004672", "GO:0004674", "GO:0106310", "GO:0016887", "GO:0002949"]
ASSAYED = ["Q9UYB9", "Q58530", "Q97ZY9"]


def main() -> None:
    con = sqlite3.connect(DB, uri=True)
    leaves = {a for (a,) in con.execute("select accession from leaf where family='PTHR12209'")}
    rows = []
    for term in TERMS:
        page = 1
        while True:
            reply = requests.get(
                URL,
                params={"geneProductId": ",".join(sorted(leaves | set(ASSAYED))), "goId": term,
                        "goUsage": "exact", "limit": 100, "page": page},
                headers={"Accept": "application/json"}, timeout=40)
            reply.raise_for_status()
            data = reply.json()
            for r in data["results"]:
                acc = r["geneProductId"].split(":")[1]
                rows.append((term, r["goEvidence"], acc, r["symbol"], str(r["taxonId"]), r["reference"],
                             r["assignedBy"], str(acc in leaves)))
            if page >= data["pageInfo"]["total"]:
                break
            page += 1
    print("term\tevidence\taccession\tsymbol\ttaxon\treference\tassigned_by\tin_tree")
    for row in sorted(set(rows)):
        print("\t".join(row))


if __name__ == "__main__":
    main()
