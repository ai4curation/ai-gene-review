"""Retrieve the original human-human IntAct records for each reviewed binding pair."""

import requests

PARTNERS = {
    "Q13405": {
        ("32814053", "P16284"),
        ("32814053", "P23560-2"),
        ("32814053", "Q86V38"),
        ("32814053", "Q8WXH2"),
        ("33961781", "P84098"),
    }
}

for accession, partners in PARTNERS.items():
    page = 0
    found = []
    while True:
        reply = requests.post(
            "https://www.ebi.ac.uk/intact/ws/interaction/list",
            params={"query": accession, "pageSize": 200, "page": page, "draw": 1},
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
            if accession not in (a.split("-")[0], b.split("-")[0]):
                continue
            pmid = str(hit["publicationPubmedIdentifier"])
            partner = b if a.split("-")[0] == accession else a
            for wanted in (
                (partner, partner.split("-")[0]) if "-" in partner else (partner,)
            ):
                if (pmid, wanted) not in partners:
                    continue
                found.append(
                    (
                        pmid,
                        wanted,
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
        print(accession, *row, sep="\t")
