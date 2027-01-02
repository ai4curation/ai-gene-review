"""Identify deposited uS2 protein entities and their chain-level SIFTS accessions."""
import csv
import re
import sys

import requests

PDB_IDS = ("3j9m", "5mrc", "6xyw", "5x8p", "4v4q")


def pdbe(session, endpoint, pdb):
    response = session.get(f"https://www.ebi.ac.uk/pdbe/api/{endpoint}/{pdb}", timeout=60)
    response.raise_for_status()
    return response.json()[pdb]


def main():
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(("PDB", "PMID", "entity", "deposited_molecule", "author_chain", "SIFTS_UniProt"))
    with requests.Session() as session:
        for pdb in PDB_IDS:
            molecules = pdbe(session, "pdb/entry/molecules", pdb)
            records = pdbe(session, "mappings/uniprot", pdb)["UniProt"]
            citation = session.get(f"https://data.rcsb.org/rest/v1/core/entry/{pdb}", timeout=60)
            citation.raise_for_status()
            pmid = citation.json()["rcsb_primary_citation"]["pdbx_database_id_PubMed"]
            extracted = []
            for molecule in molecules:
                names = [n for n in molecule["molecule_name"] if re.search(r"\buS2[mc]?\b", n, re.I)]
                if not names:
                    continue
                for acc, record in sorted(records.items()):
                    chains = {m["chain_id"] for m in record["mappings"]
                              if str(m["entity_id"]) == str(molecule["entity_id"])}
                    for chain in sorted(chains):
                        assert chain in molecule["in_chains"]
                        extracted.append((pdb, pmid, molecule["entity_id"], names[0], chain, acc))
            if not extracted:
                raise ValueError(f"No uS2 chain mapping found for {pdb}")
            out.writerows(extracted)


if __name__ == "__main__":
    main()
