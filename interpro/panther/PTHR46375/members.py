"""Print UniProt gene identifiers and current assignments for the compared vertebrate proteins."""
import requests

accessions = ("C9JR72", "Q9P2K6", "Q8C828", "A0A8V0Z2K6", "H9G966", "H2LJG7",
              "A0A8M9Q942", "A0A8M1PS76", "X1WCK8", "H2MPP3", "A0A2R8QC39", "A4IGE1", "Q8BFQ9", "F1P5X6")
def protein(accession):
    r = requests.get(f"https://rest.uniprot.org/uniprotkb/{accession}.json", timeout=40)
    r.raise_for_status()
    return r.json()
for accession in accessions:
    data = protein(accession)
    inactive = data.get("inactiveReason", {})
    if inactive.get("mergeDemergeTo"):
        dest, = inactive["mergeDemergeTo"]
        data = protein(dest)
    names = [gene["geneName"]["value"] for gene in data.get("genes", []) if "geneName" in gene]
    groups = [ref["id"] for ref in data.get("uniProtKBCrossReferences", []) if ref["database"] == "PANTHER"]
    print(accession, data.get("primaryAccession", "-"), data.get("organism", {}).get("scientificName", "-"),
          ",".join(names) or "-", ",".join(groups) or "-", inactive.get("inactiveReasonType", "active"), sep="\t")
