"""Print positive HuRI records for the two partners in the human MGME1 GOA rows."""

import requests

records = []
page = 0
while True:
    response = requests.post(
        "https://www.ebi.ac.uk/intact/ws/interaction/list",
        params={"query": "Q9BQP7", "pageSize": 175, "page": page, "draw": 1},
        timeout=60,
    )
    response.raise_for_status()
    result = response.json()
    records.extend(result["data"])
    if len(records) >= result["recordsFiltered"]:
        break
    if not result["data"]:
        raise ValueError("Incomplete IntAct result")
    page += 1
rows = []
for r in records:
    a, b = r["uniqueIdA"], r["uniqueIdB"]
    if (
        r["publicationPubmedIdentifier"] == "32296183"
        and not r["negative"]
        and "Q9BQP7" in (a, b)
        and {a, b}.intersection({"Q9NRD5", "Q9UHG0"})
    ):
        rows.append(
            (
                r["publicationPubmedIdentifier"],
                a,
                b,
                r["detectionMethod"],
                r["expansionMethod"] or "none",
                str(r["taxIdA"]),
                str(r["taxIdB"]),
                r["ac"],
            )
        )
print(
    "PMID",
    "participant A",
    "participant B",
    "detection method",
    "complex expansion",
    "taxid A",
    "taxid B",
    "IntAct interaction",
    sep="\t",
)
for row in sorted(set(rows)):
    print(*row, sep="\t")
