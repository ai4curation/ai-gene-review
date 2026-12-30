"""Write the GO mapping lines, accession identities used for MPIG6B."""
import csv
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
MAPPINGS = {
    "interpro2go": {"InterPro:IPR028070"},
    "uniprotkb_sl2go": {"UniProtKB-SubCell:SL-0039", "UniProtKB-SubCell:SL-0095", "UniProtKB-SubCell:SL-0132"},
}


def source_rows():
    for table, keys in MAPPINGS.items():
        url = f"https://current.geneontology.org/ontology/external2go/{table}"
        response = requests.get(url, timeout=45)
        response.raise_for_status()
        rows = [line for line in response.text.splitlines() if line.split(" ", 1)[0] in keys]
        if {line.split()[0] for line in rows} != keys:
            raise ValueError(f"Missing a source mapping in {table}")
        for line in rows:
            yield table, url, line

    for accession in ("O95866", "D7PDD4", "Q9JL99"):
        url = f"https://rest.uniprot.org/uniprotkb/{accession}.json"
        response = requests.get(url, timeout=45)
        response.raise_for_status()
        entry = response.json()
        families = [x["id"] for x in entry["uniProtKBCrossReferences"] if x["database"] == "PANTHER"]
        values = [entry["primaryAccession"], entry["genes"][0]["geneName"]["value"],
                  entry["organism"]["scientificName"], entry["proteinDescription"]["recommendedName"]["fullName"]["value"],
                  *families]
        yield "UniProtKB", url, " | ".join(values)


if __name__ == "__main__":
    rows = list(source_rows())
    with (HERE / "records.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["source", "url", "record"])
        writer.writerows(rows)
