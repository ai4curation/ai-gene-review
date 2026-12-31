"""Print KY location mappings, mouse experimental attribution and zebrafish locus cross-references."""
import requests


def get(url):
    response = requests.get(url, timeout=40)
    response.raise_for_status()
    return response


prefixes = ("UniProtKB-SubCell:SL-0090 ", "UniProtKB-SubCell:SL-0314 ")
for line in get("https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go").text.splitlines():
    if line.startswith(prefixes):
        print(line)

mouse = get("https://rest.uniprot.org/uniprotkb/Q8C8H8.json").json()
for ref in mouse["references"]:
    if any(x["database"] == "PubMed" and x["id"] == "15385448" for x in ref["citation"]["citationCrossReferences"]):
        print(mouse["primaryAccession"], mouse["organism"]["scientificName"], "PMID:15385448",
              " | ".join(ref["referencePositions"]), sep="\t")

fish = get("https://rest.uniprot.org/uniprotkb/A0A8M9PSF2.json").json()
zfin, = [x["id"] for x in fish["uniProtKBCrossReferences"] if x["database"] == "ZFIN"]
for row in get("https://zfin.org/downloads/ensembl_1_to_1.txt").text.splitlines():
    if row.split("\t")[-1] == "ENSDARG00000074036":
        if row.split("\t")[0] != zfin:
            raise ValueError("Ensembl and UniProt identifiers point to different ZFIN genes")
        print("ZFIN", row, sep="\t")
        break
else:
    raise ValueError("No Ensembl–ZFIN link for the experimental zebrafish locus")
print(fish["primaryAccession"], fish["organism"]["scientificName"], "ZFIN", zfin, sep="\t")
