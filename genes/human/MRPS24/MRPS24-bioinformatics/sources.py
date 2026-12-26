"""Extract the source mapping lines, study identifiers and gene-model features used in the review."""
import hashlib
import io
from functools import lru_cache

import openpyxl
import requests


@lru_cache(maxsize=None)
def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


def main():
    mapping_base = "https://current.geneontology.org/ontology/external2go/"
    for filename, prefix in (("interpro2go", "InterPro:IPR026146 "), ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 ")):
        for line in get(mapping_base + filename).text.splitlines():
            if line.startswith(prefix):
                print(line)
    workbook = get("https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx").content
    book = openpyxl.load_workbook(io.BytesIO(workbook), read_only=True, data_only=True)
    print("PMID:34800366 Table S1 mmc2.xlsx sha256", hashlib.sha256(workbook).hexdigest())
    for i, row in enumerate(book.worksheets[1].values, 1):
        if row[4] == "Q96EL2" and "MRPS24" in str(row[7]).split(";"):
            print(f"PMID:34800366 Table S1 worksheet 2 row {i}", f"group {row[0]}", f"accessions {row[2]}",
                  f"majority {row[3]}", f"leading {row[4]}", sep="\t")
    for pdb in ("3j9m", "3jd5", "7qi4", "6zm5", "8any"):
        mappings = get("https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/" + pdb).json()[pdb]["UniProt"]
        for acc, entry in mappings.items():
            if acc in ("Q96EL2", "Q2M2T7"):
                for chain in sorted({m["chain_id"] for m in entry["mappings"]}):
                    print("PDBe", pdb.upper(), chain, acc, entry["name"], sep="\t")
        publications = get("https://www.ebi.ac.uk/pdbe/api/pdb/entry/publications/" + pdb).json()[pdb]
        articles = sorted({(str(ref["pubmed_id"]), ref["title"]) for ref in publications
                           if ref.get("pubmed_id") and ref.get("type") == "J"})
        for pmid, title in articles:
            print("PDB citation", pdb.upper(), pmid, title, sep="\t")
    accessions = ("A0A2A6B2Y8", "A0A2A6B786", "A0A2A6B990", "A0A2A6BHD9", "A0A2A6BTV2", "A0A2A6CC69", "Q688C0")
    for acc in accessions:
        entry = get(f"https://rest.uniprot.org/uniprotkb/{acc}.json").json()
        xrefs = entry["uniProtKBCrossReferences"]
        signatures = sorted(ref["id"] for ref in xrefs if ref["database"] == "InterPro")
        models = sorted(ref["id"] for ref in xrefs if ref["database"] in {"EnsemblMetazoa","WormBase"})
        print("UniProt", acc, entry["organism"]["scientificName"], entry["sequence"]["length"],
              "|".join(models), "|".join(signatures), sep="\t")
    domains = get("https://www.ebi.ac.uk/interpro/api/entry/interpro/protein/uniprot/A0A2A6BTV2/").json()
    for domain in domains["results"]:
        meta = domain["metadata"]
        for location in domain["proteins"][0]["entry_protein_locations"]:
            for fragment in location["fragments"]:
                print("InterPro", "A0A2A6BTV2", meta["accession"], meta["name"], fragment["start"], fragment["end"], sep="\t")
    legacy = get("https://rest.uniprot.org/uniprotkb/P82668.json").json()
    successors = legacy["inactiveReason"]["mergeDemergeTo"]
    for accession in successors:
        record = get(f"https://rest.uniprot.org/uniprotkb/{accession}.json").json()
        print("UniProt history", "P82668", legacy["inactiveReason"]["inactiveReasonType"],
              accession, record["primaryAccession"], record["genes"][0]["geneName"]["value"],
              record["organism"]["scientificName"], sep="\t")
    donor = get("https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=Q2M2T7&taxonId=9913&limit=200").json()
    assert len(donor["results"]) == donor["numberOfHits"]
    for row in sorted(donor["results"], key=lambda r: (r["goId"], r["goEvidence"], r["reference"])):
        if row["goId"] in {"GO:0003735","GO:0005763","GO:0032543"} and row["reference"].startswith("PMID:"):
            print("QuickGO", row["geneProductId"], row["goId"], row["goEvidence"], row["reference"], sep="\t")


if __name__ == "__main__":
    main()
