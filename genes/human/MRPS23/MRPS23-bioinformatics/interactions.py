"""Read the human-human IntAct experiment records for the three human IPI pairs."""
import csv
import sys

import requests


def main():
    pairs = {("25416956", "Q8N6Y0"), ("32296183", "O15160"), ("32296183", "O15499")}
    page = 0
    hits = set()
    while True:
        response = requests.post("https://www.ebi.ac.uk/intact/ws/interaction/list",
                                 params={"query": "Q9Y3D9", "pageSize": 200, "page": page, "draw": 1}, timeout=45)
        response.raise_for_status()
        result = response.json()
        for row in result["data"]:
            if row["negative"] or {str(row["taxIdA"]), str(row["taxIdB"])} != {"9606"}:
                continue
            a, b = row["uniqueIdA"], row["uniqueIdB"]
            if "Q9Y3D9" not in (a, b):
                continue
            partner = b if a == "Q9Y3D9" else a
            pmid = str(row["publicationPubmedIdentifier"])
            if (pmid, partner) in pairs:
                hits.add((pmid, partner, a, b, row["detectionMethod"], row["expansionMethod"] or "none", row["ac"]))
        page += 1
        if page * 200 >= result["recordsFiltered"]:
            break
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("PMID", "GO partner", "human participant A", "human participant B", "assay", "complex expansion", "IntAct identifier"))
    writer.writerows(sorted(hits))


if __name__ == "__main__":
    main()
