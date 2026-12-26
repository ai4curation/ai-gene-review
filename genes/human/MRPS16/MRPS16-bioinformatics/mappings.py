"""Print bS16m mapping lines, ARBA input conditions and structural chain identities."""
import json
import requests


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


def main():
    base = "https://current.geneontology.org/ontology/external2go/"
    for name, prefix in (("interpro2go", "InterPro:IPR000307 "), ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 ")):
        lines = [line for line in get(base+name).text.splitlines() if line.startswith(prefix)]
        if not lines:
            raise ValueError(f"No mapping found for {prefix}")
        for line in lines:
            print(line)
    for accession in ("ARBA00028608", "ARBA00088365"):
        rule = get("https://rest.uniprot.org/arba/" + accession + ".json").json()
        count = 0
        for i, item in enumerate(rule["mainRule"]["conditionSets"], 1):
            conditions = item["conditions"]
            if any(value.get("value") == "3.30.1320.10:FF:000004" for condition in conditions
                   for value in condition["conditionValues"]):
                print(accession, f"condition set {i}", json.dumps(conditions, sort_keys=True, separators=(",",":")), sep="\t")
                count += 1
        assert count > 0
    for pdb, accession in (("3j9m","Q9Y3D3"),("7qi4","Q9Y3D3"),("6zm5","Q9Y3D3"),("3jd5","P82915")):
        entry = get("https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/"+pdb).json()[pdb]["UniProt"][accession]
        chains = sorted({mapping["chain_id"] for mapping in entry["mappings"]})
        print("PDBe", pdb.upper(), accession, entry["name"], ",".join(chains), sep="\t")
        if pdb in ("3j9m", "7qi4"):
            records = get("https://www.ebi.ac.uk/pdbe/api/pdb/entry/polymer_coverage/" + pdb).json()[pdb]
            for molecule in records["molecules"]:
                for chain in molecule["chains"]:
                    if chain["chain_id"] not in chains:
                        continue
                    for segment in chain["observed"]:
                        start = segment["start"]["author_residue_number"]
                        end = segment["end"]["author_residue_number"]
                        print("PDBe observed", pdb.upper(), accession, chain["chain_id"],
                              f"author residues {start}–{end}", sep="\t")


if __name__ == "__main__":
    main()
