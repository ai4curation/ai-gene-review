"""Report the ARBA conditions that match human mL48 and its source mappings."""

import requests


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


base = "https://rest.uniprot.org/"
record = get(base + "uniprotkb/Q96GC5.json").json()
taxonomy = get(base + "taxonomy/9606.json").json()
ancestors = {str(t["taxonId"]) for t in taxonomy["lineage"]}
for rule, domain_ids, taxon in [
    ("ARBA00028608", {"3.30.70.600:FF:000006"}, "2759"),
    ("ARBA00029180", {"IPR027486", "IPR036838"}, "314146"),
]:
    assert taxon in ancestors
    terms = get(base + "arba/" + rule + ".json").json()["mainRule"]["conditionSets"]
    for i, group in enumerate(terms, 1):
        domains = set()
        clades = {}
        for condition in group["conditions"]:
            if condition["isNegative"]:
                break
            values = condition["conditionValues"]
            if condition["type"] == "taxon":
                clades.update({v["cvId"]: v["value"] for v in values})
            elif condition["type"] in ("FunFam id", "InterPro id"):
                domains.update(v["value"] for v in values)
            else:
                break
        else:
            if domains == domain_ids and set(clades) == {taxon}:
                print("ARBA conditions", rule, i, ",".join(sorted(domains)),
                      taxon, clades[taxon], sep="\t")
                break
    else:
        raise ValueError(f"No matching condition set in {rule}")
    for identifier in sorted(domain_ids):
        (xref,) = [x for x in record["uniProtKBCrossReferences"] if x["id"] == identifier]
        print("UniProt cross-reference", "Q96GC5", xref["database"], identifier, sep="\t")

for key, prefix in [
    ("interpro2go", "InterPro:IPR027487 "),
    ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 "),
]:
    text = get("https://current.geneontology.org/ontology/external2go/" + key).text
    rows = [line for line in text.splitlines() if line.startswith(prefix)]
    assert rows, key
    print(*rows, sep="\n")

entry = get("https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR027487/").json()["metadata"]
assert any(r["id"] == "IPR027487" for r in record["uniProtKBCrossReferences"])
print("InterPro entry", entry["accession"], entry["name"]["name"], "Q96GC5", sep="\t")
