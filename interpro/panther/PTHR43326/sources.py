"""Recover the classification cross-references, gene aliases and GO obsoletion advice."""
import csv
import sys

import requests


def main():
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("source", "record", "field", "value"))
    accessions = ("Q96GW9", "P22438", "O67298", "Q9M2T9", "Q8IJ60", "Q8I716", "M4CSG7",
                  "A0A078HR92", "B8CA56", "A8BY75")
    response = requests.get(
        "https://rest.uniprot.org/uniprotkb/accessions",
        params={"accessions": ",".join(accessions), "format": "json"}, timeout=60,
    )
    response.raise_for_status()
    for rec in sorted(response.json()["results"], key=lambda row: row["primaryAccession"]):
        acc = rec["primaryAccession"]
        for xref in rec["uniProtKBCrossReferences"]:
            if xref["database"] == "PANTHER" and ":SF" in xref["id"]:
                writer.writerow(("UniProt", acc, "PANTHER", xref["id"]))
        for gene in rec.get("genes", []):
            for key in ("orderedLocusNames", "orfNames"):
                for name in gene.get(key, []):
                    writer.writerow(("UniProt", acc, key, name["value"]))
    response = requests.get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi",
        params={"db": "gene", "id": "810497,810211", "retmode": "json"}, timeout=60,
    )
    response.raise_for_status()
    genes = response.json()["result"]
    for uid in sorted(genes["uids"]):
        rec = genes[uid]
        writer.writerow(("NCBI Gene", uid, rec["otheraliases"], rec["name"]))
    response = requests.get(
        "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0006431", timeout=60,
    )
    response.raise_for_status()
    term = response.json()["results"][0]
    writer.writerow(("GO", term["id"], term["name"], term["comment"]))


if __name__ == "__main__":
    main()
