"""Select human IntAct interactions matching a GOA IPI publication and its WITH/FROM partner."""
import argparse
import csv
import sys

import requests
import yaml

API = "https://www.ebi.ac.uk/intact/ws/interaction/list"


def fetch(accession, goa):
    with open(goa) as stream:
        targets = {(row["REFERENCE"], partner.removeprefix("UniProtKB:"))
                   for row in csv.DictReader(stream, delimiter="\t")
                   if row["GENE PRODUCT ID"] == accession and row["GO EVIDENCE CODE"] == "IPI"
                   for partner in row["WITH/FROM"].replace(",", "|").split("|")
                   if partner.startswith("UniProtKB:")}
    hits = {}
    page = 0
    while True:
        response = requests.post(API, params={"query": accession, "pageSize": 200, "page": page, "draw": 1}, timeout=35)
        response.raise_for_status()
        result = response.json()
        for item in result["data"]:
            if item["negative"] or any(str(item[key]) != "9606" for key in ("taxIdA", "taxIdB")):
                continue
            a, b = item["uniqueIdA"], item["uniqueIdB"]
            pmid = f'PMID:{item["publicationPubmedIdentifier"]}'
            for query, other in ((a, b), (b, a)):
                if query.partition("-")[0] != accession:
                    continue
                for partner in {other, other.partition("-")[0]}:
                    if (pmid, partner) in targets:
                        hits[pmid, partner, item["ac"]] = dict(
                            publication=pmid, go_partner=partner, participant_a=a, participant_b=b,
                            assay=item["detectionMethod"], complex_expansion=item["expansionMethod"] or "none",
                            interaction_id=item["ac"])
        page += 1
        if page * 200 >= result["recordsFiltered"]:
            break
        if not result["data"]:
            raise ValueError("IntAct returned an empty page before the end of the result set")
    return dict(source="IntAct", source_url=API, interaction_url="https://www.ebi.ac.uk/intact/interaction/{interaction_id}",
                query_accession=accession, records=[hits[key] for key in sorted(hits)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("accession")
    parser.add_argument("goa")
    args = parser.parse_args()
    yaml.safe_dump(fetch(args.accession, args.goa), sys.stdout, sort_keys=False)
