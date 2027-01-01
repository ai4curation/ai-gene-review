"""Report the live ARBA conditions that match Candida albicans UAP1."""
import json
from urllib.request import Request, urlopen

UNIPROT = "https://rest.uniprot.org"
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms"
ACCESSION = "A0A1D8PNG6"
RULE_TERMS = {
    "ARBA00088797": "GO:0003977",
    "ARBA00089017": "GO:0052630",
    "ARBA00085151": "GO:0019276",
    "ARBA00029007": "GO:0009791",
    "ARBA00028277": "GO:0048608",
}
FEATURE_DATABASES = {"FunFam id": "FunFam", "InterPro id": "InterPro", "PANTHER id": "PANTHER"}


def fetch(url):
    with urlopen(Request(url, headers={"Accept": "application/json"}), timeout=40) as response:
        return json.load(response), response.headers.get("X-UniProt-Release")


def matches(condition, features, lineage):
    if len(condition["conditionValues"]) != 1 or condition.keys() - {"type", "conditionValues", "isNegative"}:
        raise ValueError(f"Unrecognized condition: {condition}")
    value = condition["conditionValues"][0]
    kind = condition["type"]
    if kind == "taxon":
        present = int(value["cvId"]) in lineage
    else:
        present = (FEATURE_DATABASES[kind], value["value"]) in features
    return not present if condition.get("isNegative") else present


def main():
    entry_url = f"{UNIPROT}/uniprotkb/{ACCESSION}.json"
    protein, release = fetch(entry_url)
    print(entry_url, release, "entry version", protein["entryAudit"]["entryVersion"])
    features = {(x["database"], x["id"]) for x in protein["uniProtKBCrossReferences"]}
    taxon_id = protein["organism"]["taxonId"]
    taxon, _ = fetch(f"{UNIPROT}/taxonomy/{taxon_id}.json")
    lineage = {t["taxonId"] for t in taxon["lineage"]} | {taxon_id}
    for rule_id, term_id in RULE_TERMS.items():
        url = f"{UNIPROT}/arba/{rule_id}.json"
        record, rule_release = fetch(url)
        rule = record["mainRule"]
        outputs = {a.get("dbReference", {}).get("id") for a in rule["annotations"]}
        if rule_release != release or record.get("otherRules") or term_id not in outputs:
            raise ValueError(f"Rule has changed: {url}")
        alternatives = rule["conditionSets"]
        for index, branch in enumerate(alternatives, start=1):
            if branch.keys() != {"conditions"}:
                raise ValueError(f"Unrecognized condition set: {branch}")
            if all(matches(c, features, lineage) for c in branch["conditions"]):
                print(url, term_id, f"{index}/{len(alternatives)}", json.dumps(branch["conditions"]))
        term_url = f"{QUICKGO}/{term_id}/constraints"
        record, _ = fetch(term_url)
        term = record["results"][0]
        print(term_url, term["definition"]["text"], "obsolete:", term["isObsolete"])
        if term_id == "GO:0048608":
            print("Fungal sorus child:", any(c["id"] == "GO:0099121" for c in term["children"]))
        if term["isObsolete"]:
            history_url = f"{QUICKGO}/{term_id}/history"
            history, _ = fetch(history_url)
            for event in history["results"][0]["history"]:
                if event["category"] == "OBSOLETION":
                    print(history_url, event["timestamp"], event["text"])


if __name__ == "__main__":
    main()
