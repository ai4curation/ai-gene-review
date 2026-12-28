"""Report the term mappings and the human interaction records used in the KDF1 review."""
import requests

def get_lines(mapping, prefixes):
    url = f"https://current.geneontology.org/ontology/external2go/{mapping}"
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    for prefix in prefixes:
        matches = [line for line in response.text.splitlines() if line.startswith(prefix + " ")]
        if not matches:
            raise ValueError(f"Missing {prefix} in {mapping}")
        for match in matches:
            print(match)

def human_interactions():
    url = "https://www.ebi.ac.uk/intact/ws/interaction/list"
    response = requests.post(url, params={"query": "Q8NAX2", "pageSize": 100, "page": 0, "draw": 1}, timeout=40)
    response.raise_for_status()
    page = response.json()
    if len(page["data"]) < page["recordsFiltered"]:
        raise ValueError("Additional IntAct pages needed")
    for row in sorted(page["data"], key=lambda x: x["ac"]):
        if str(row["publicationPubmedIdentifier"]) != "32296183" or row["negative"]:
            continue
        a,b = ("A","B") if row["uniqueIdA"].split("-")[0] == "Q8NAX2" else ("B","A")
        if row["uniqueId"+b].split("-")[0] in {"P78424","Q03989","Q8TD10"}:
            print("IntAct", row["ac"], row["uniqueId"+a], row["taxId"+a], row["uniqueId"+b],
                  row["taxId"+b], row["detectionMethod"], row["publicationPubmedIdentifier"], sep="\t")

if __name__ == "__main__":
    get_lines("interpro2go", ["InterPro:IPR028003"])
    get_lines("uniprotkb_sl2go", ["UniProtKB-SubCell:SL-0086", "UniProtKB-SubCell:SL-0038"])
    human_interactions()
