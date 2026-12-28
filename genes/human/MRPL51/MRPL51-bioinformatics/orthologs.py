"""Compare human and bovine mL51 over the regions identified in PMID:20601428, Table 1."""

import requests

for accession in ("Q4U2R6", "P0C2B6"):
    response = requests.get(
        f"https://rest.uniprot.org/uniprotkb/{accession}.json", timeout=40
    )
    response.raise_for_status()
    record = response.json()
    sequence = record["sequence"]["value"]
    for start, end in ((102, 113),):
        print(
            "UniProt sequence",
            accession,
            record["organism"]["scientificName"],
            record["entryAudit"]["sequenceVersion"],
            start,
            end,
            sequence[start - 1 : end],
            sep="\t",
        )

for code in ("3j7y", "3j9m"):
    response = requests.get(
        f"https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/{code}", timeout=40
    )
    response.raise_for_status()
    for m in response.json()[code]["UniProt"]["Q4U2R6"]["mappings"]:
        print(
            "PDBe SIFTS",
            code,
            "Q4U2R6",
            m["chain_id"],
            m["unp_start"],
            m["unp_end"],
            sep="\t",
        )
