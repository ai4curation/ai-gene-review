"""Identify uS14 entities by deposited molecule name and map author chains by SIFTS."""
import csv
import sys

import requests


def main():
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(("PDB", "PMID", "entity", "molecule", "author_chain", "UniProt"))
    with requests.Session() as session:
        for pdb in ("3j9m", "5mrc", "6xyw", "5x8p", "4v4q"):
            def load(endpoint):
                response = session.get(f"https://www.ebi.ac.uk/pdbe/api/{endpoint}/{pdb}",
                                       timeout=60)
                response.raise_for_status()
                return response.json()[pdb]

            molecules = load("pdb/entry/molecules")
            mappings = load("mappings/uniprot")["UniProt"]
            citation = session.get(f"https://data.rcsb.org/rest/v1/core/entry/{pdb}", timeout=60)
            citation.raise_for_status()
            pmid = citation.json()["rcsb_primary_citation"]["pdbx_database_id_PubMed"]
            for mol in molecules:
                names = [n for n in mol["molecule_name"] if "us14" in n.lower()]
                if not names:
                    continue
                for acc, mapping in sorted(mappings.items()):
                    chains = sorted({m["chain_id"] for m in mapping["mappings"]
                                     if str(m["entity_id"]) == str(mol["entity_id"])})
                    for chain in chains:
                        assert chain in mol["in_chains"]
                        out.writerow((pdb, pmid, mol["entity_id"],
                                      names[0], chain, acc))


if __name__ == "__main__":
    main()
