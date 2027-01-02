"""Report the feature and taxonomic inputs matched by the three human MYBPC ARBA rows."""
from functools import cache
import csv
import sys
from pathlib import Path
import requests

session = requests.Session()


@cache
def get(path):
    response = session.get("https://rest.uniprot.org/" + path + ".json", timeout=20)
    response.raise_for_status()
    return response.json()


def matched_condition(condition, xrefs, taxa):
    if condition["isNegative"] or len(condition["conditionValues"]) != 1:
        raise ValueError("Review the updated ARBA rule syntax before interpreting it")
    value = condition["conditionValues"][0]
    kind = condition["type"]
    if kind == "taxon":
        if value["cvId"] in taxa:
            return f"{value['value']} (NCBITaxon:{value['cvId']})"
    elif kind in {"InterPro id", "FunFam id"}:
        if (kind.removesuffix(" id"), value["value"]) in xrefs:
            return value["value"]
    else:
        raise ValueError(f"Unrecognized ARBA condition {kind}")
    return None


writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["gene", "accession", "rule", "modified", "condition set", "rule condition sets", "matched inputs"])
for gene in ("MYBPC1", "MYBPC2", "MYBPC3"):
    with Path(f"genes/human/{gene}/{gene}-goa.tsv").open() as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    for row in rows:
        if row["GO EVIDENCE CODE"] != "IEA" or not row["WITH/FROM"].startswith("ARBA:"):
            continue
        rid = row["WITH/FROM"].split(":")[1]
        accession = row["GENE PRODUCT ID"]
        record = get("uniprotkb/" + accession)
        xrefs = {(x["database"], x["id"]) for x in record["uniProtKBCrossReferences"]}
        org = get("taxonomy/" + str(record["organism"]["taxonId"]))
        taxa = {str(x["taxonId"]) for x in org["lineage"]} | {str(org["taxonId"])}
        rule = get("arba/" + rid)
        sets = rule["mainRule"]["conditionSets"]
        for i, group in enumerate(sets, start=1):
            matches = [matched_condition(cond, xrefs, taxa) for cond in group["conditions"]]
            if matches and all(matches):
                writer.writerow([gene, accession, rid, rule["modifiedDate"], i, len(sets), " | ".join(matches)])
