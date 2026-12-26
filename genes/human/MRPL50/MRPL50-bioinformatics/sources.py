"""Report primary mapping records for human mL50, its bilaterian homologs and yeast structural comparators."""

import requests


def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


base = "https://current.geneontology.org/ontology/external2go/"
for mapping, prefix in [
    ("interpro2go", "InterPro:IPR018305 "),
    ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 "),
]:
    lines = [
        line
        for line in get(base + mapping).text.splitlines()
        if line.startswith(prefix)
    ]
    assert lines, mapping
    for line in lines:
        print(line)

for accession in ("Q8N5N7", "Q2KI49", "Q9V3E3", "Q02204", "P53724"):
    up = get("https://rest.uniprot.org/uniprotkb/" + accession + ".json").json()
    name = (
        up["proteinDescription"]
        .get("recommendedName", {})
        .get("fullName", {})
        .get("value")
    )
    if name:
        print("Protein name", accession, name, sep="\t")
    if accession == "Q8N5N7":
        for feature in up["features"]:
            if feature.get("featureId") == "VSP_056091":
                alternative = feature["alternativeSequence"]
                print(
                    "UniProt isoform feature",
                    accession,
                    feature["featureId"],
                    feature["location"]["start"]["value"],
                    feature["location"]["end"]["value"],
                    alternative["originalSequence"],
                    *alternative["alternativeSequences"],
                    sep="\t",
                )
    for gene in up.get("genes", []):
        symbols = [gene["geneName"]["value"]] if "geneName" in gene else []
        symbols += [
            g["value"]
            for key in ("orderedLocusNames", "synonyms")
            for g in gene.get(key, [])
        ]
        print(
            "UniProtKB",
            accession,
            up["primaryAccession"],
            up["organism"]["scientificName"],
            *symbols,
            sep="\t",
        )
    if accession == "Q2KI49":
        for reference in up.get("references", []):
            citations = reference["citation"].get("citationCrossReferences", [])
            if any(
                ref["database"] == "PubMed" and ref["id"] == "11551941"
                for ref in citations
            ):
                print(
                    "UniProtKB",
                    accession,
                    "PMID:11551941",
                    *reference["referencePositions"],
                    sep="\t",
                )
    for ref in up.get("uniProtKBCrossReferences", []):
        if ref["database"] in ("FlyBase", "SGD"):
            print("UniProtKB", accession, ref["database"], ref["id"], sep="\t")
for code, accession in [
    ("3j7y", "Q8N5N7"),
    ("3j9m", "Q8N5N7"),
    ("5ool", "Q8N5N7"),
    ("5oom", "Q8N5N7"),
    ("7qi4", "Q8N5N7"),
    ("6zm5", "Q8N5N7"),
    ("3j6b", "Q02204"),
    ("3j6b", "P53724"),
]:
    title = get("https://www.ebi.ac.uk/pdbe/api/pdb/entry/summary/" + code).json()[
        code
    ][0]["title"]
    print("PDBe title", code, title, sep="\t")
    entries = get("https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/" + code).json()[
        code
    ]["UniProt"]
    maps = entries.get(accession, {}).get("mappings", [])
    if not maps:
        print("PDBe SIFTS", code, accession, "no mapped chain", sep="\t")
    for m in maps:
        print(
            "PDBe SIFTS",
            code,
            accession,
            m["chain_id"],
            m["unp_start"],
            m["unp_end"],
            sep="\t",
        )
