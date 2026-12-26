"""Retrieve mammalian mS26 features and the source records for selected animal homologs."""
import requests

ACCESSIONS = ("Q9BYN8", "Q3SZ86", "A7RID0", "B3S2W5", "F6UZJ4", "A0A9L0SH62", "A0A3Q2HZ26", "E9FRZ3")


def main():
    for accession in ACCESSIONS:
        response = requests.get(f"https://rest.uniprot.org/uniprotkb/{accession}.json", timeout=45)
        response.raise_for_status()
        record = response.json()
        seq = record["sequence"]["value"]
        organism = record["organism"]["scientificName"]
        print("UniProt", accession, organism, record["proteinExistence"], f"length {len(seq)}", sep="\t")
        for xref in record["uniProtKBCrossReferences"]:
            if xref["database"] == "InterPro" and xref["id"] == "IPR026140":
                print("InterPro", accession, xref["id"], organism, sep="\t")
            if xref["database"] == "Ensembl" and organism == "Equus caballus":
                for prop in xref["properties"]:
                    if prop["key"] == "GeneId":
                        print("Ensembl", accession, xref["id"], prop["value"], sep="\t")
        for motif in ("RKTRHDPP", "RKTRHDPL"):
            if motif in seq:
                print("UniProt", accession, f"residues {seq.index(motif)+1}–{seq.index(motif)+len(motif)}", motif, sep="\t")
        if accession == "Q3SZ86":
            for feature in record["features"]:
                if feature["type"] in ("Transit peptide", "Chain"):
                    loc = feature["location"]
                    print("UniProt", accession, feature["type"], loc["start"]["value"], loc["end"]["value"], sep="\t")
            for ref in record["references"]:
                if any(x.get("id") == "10751423" for x in ref["citation"].get("citationCrossReferences", [])):
                    print("UniProt", accession, "PMID:10751423", " | ".join(ref["referencePositions"]), sep="\t")


if __name__ == "__main__":
    main()
