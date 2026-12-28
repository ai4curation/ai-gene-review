"""Compare human and bovine mL49 over the regions identified in PMID:20601428, Table 1."""

import requests

for accession in ("Q13405", "Q5EA71"):
    response = requests.get(
        f"https://rest.uniprot.org/uniprotkb/{accession}.json", timeout=40
    )
    response.raise_for_status()
    record = response.json()
    sequence = record["sequence"]["value"]
    for start, end in ((38, 46), (113, 122), (123, 134), (135, 148)):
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
    for m in response.json()[code]["UniProt"]["Q13405"]["mappings"]:
        print(
            "PDBe SIFTS",
            code,
            "Q13405",
            m["chain_id"],
            m["unp_start"],
            m["unp_end"],
            sep="\t",
        )
