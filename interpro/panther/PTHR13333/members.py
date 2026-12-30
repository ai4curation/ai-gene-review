"""Report UniProt gene names, organism, PomBase locus and current family cross-reference."""
import requests

for accession in ("Q8WWC4", "Q10275", "P38300", "Q9W0X3", "Q9BRJ2", "H2MVK3", "Q32LQ2", "H2MPF8", "A0A8M1PZ80"):
    response = requests.get(f"https://rest.uniprot.org/uniprotkb/{accession}.json", timeout=30)
    response.raise_for_status()
    protein = response.json()
    names = []
    for gene in protein.get("genes", []):
        if "geneName" in gene:
            names.append(gene["geneName"]["value"])
        names.extend(entry["value"] for entry in gene.get("orderedLocusNames", []))
    xrefs = [f"{ref['database']}:{ref['id']}" for ref in protein.get("uniProtKBCrossReferences", [])
             if ref["database"] in ("PomBase", "PANTHER")]
    print(accession, protein["organism"]["scientificName"], ",".join(names), ",".join(xrefs), sep="\t")
