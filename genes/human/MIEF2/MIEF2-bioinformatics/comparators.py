"""Query human GO comparators for MiD49 membrane tethering and the fusion proposal."""
import csv
from pathlib import Path

from records import get


def main():
    base = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
    fusion = {"MIEF2": "Q96C03", "MIEF1": "Q9NQG6", "MSTO1": "Q9BUK6", "PLD6": "Q8N2A8"}
    tethering = {"MIEF2": "Q96C03", "MIEF1": "Q9NQG6", "MFF": "Q9GZY8", "FIS1": "Q9Y3D6"}
    with Path(__file__).with_name("comparators.tsv").open("w") as out:
        table = csv.writer(out, delimiter="\t", lineterminator="\n")
        table.writerow(("term", "gene", "accession", "usage", "hits", "evidence", "query"))
        for term, group in [("GO:0010636", fusion), ("GO:0180050", tethering), ("GO:0043495", tethering)]:
            for symbol, accession in group.items():
                for usage in ("exact", "descendants"):
                    response = get(base, geneProductId=accession, taxonId=9606, goId=term, goUsage=usage, limit=200)
                    data = response.json()
                    evidence = sorted({row["goId"] + " " + row["goEvidence"] for row in data["results"]})
                    table.writerow((term, symbol, accession, usage, data["numberOfHits"], "|".join(evidence), response.url))


if __name__ == "__main__":
    main()
