"""Retrieve the human MRPL32 binary-assay records corresponding to the GOA partner."""

import requests

partners = {("32296183", "Q9GZV8")}
page = 0
found = []
while True:
    reply = requests.post(
        "https://www.ebi.ac.uk/intact/ws/interaction/list",
        params={"query": "Q9BYC8", "pageSize": 200, "page": page, "draw": 1},
        timeout=45,
    )
    reply.raise_for_status()
    result = reply.json()
    for hit in result["data"]:
        if hit["negative"] or any(
            str(hit[key]) != "9606" for key in ("taxIdA", "taxIdB")
        ):
            continue
        a, b = hit["uniqueIdA"], hit["uniqueIdB"]
        if "Q9BYC8" not in (a, b):
            continue
        pmid = str(hit["publicationPubmedIdentifier"])
        partner = b if a == "Q9BYC8" else a
        if (pmid, partner) in partners:
            found.append(
                (
                    pmid,
                    partner,
                    a,
                    b,
                    hit["detectionMethod"],
                    hit["expansionMethod"] or "none",
                    hit["ac"],
                )
            )
    page += 1
    if page * 200 >= result["recordsFiltered"]:
        break
assert {(row[0], row[1]) for row in found} == partners
for row in sorted(set(found)):
    print(*row, sep="\t")
