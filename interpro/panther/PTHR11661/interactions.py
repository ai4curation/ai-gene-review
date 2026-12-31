"""Retrieve the original human-human IntAct records for each reviewed binding pair."""

import requests

PARTNERS = {
    "Q9Y3B7": {
        ("25416956", "A1L4K1"),
        ("25416956", "Q12800"),
        ("25416956", "Q13554"),
        ("25416956", "Q13557"),
        ("25416956", "Q6A162"),
        ("25416956", "Q6NT76"),
        ("25416956", "Q7RTY1"),
        ("25416956", "Q86VP1"),
        ("25416956", "Q8IX15-3"),
        ("25416956", "Q8N1B4"),
        ("25416956", "Q8ND90"),
        ("25416956", "Q96AA8"),
        ("25416956", "Q9NVV9"),
        ("25416956", "V9HW27"),
        ("27107012", "Q5JR59-3"),
        ("31515488", "Q13557"),
        ("31515488", "Q9NVV9"),
        ("32296183", "A1L4K1"),
        ("32296183", "A6NEM1"),
        ("32296183", "O43829"),
        ("32296183", "P0C7W6"),
        ("32296183", "P32856-2"),
        ("32296183", "Q13371"),
        ("32296183", "Q13554-3"),
        ("32296183", "Q13555-5"),
        ("32296183", "Q5JR59-3"),
        ("32296183", "Q6P161"),
        ("32296183", "Q6RW13-2"),
        ("32296183", "Q7Z4V0"),
        ("32296183", "Q86VP1"),
        ("32296183", "Q8N680"),
        ("32296183", "Q8ND90"),
        ("32296183", "Q8TF50"),
        ("32296183", "Q96BR9"),
        ("32296183", "Q96N16"),
        ("32296183", "Q9UBB9"),
        ("32296183", "Q9UQM7"),
    },
    "P30050": {
        ("22314232", "P27824"),
    },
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
