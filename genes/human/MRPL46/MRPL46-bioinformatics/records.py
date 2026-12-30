"""Retrieve the mL46 sequence features, database mappings, and human immunofluorescence records."""

import requests
from xml.etree import ElementTree as ET


def get(url, **params):
    r = requests.get(url, params=params or None, timeout=45)
    r.raise_for_status()
    return r


def emit(*parts):
    print(*parts, sep="\t")


def main():
    for acc in (
        "Q9H2W6",
        "P36528",
        "Q57X87",
        "Q8L7U3",
        "M4CK32",
        "A0A078HZ62",
        "A0A2G2ZVY9",
        "A0A1S4C0C6",
        "M1D4K2",
        "A0A3Q7I5Y0",
    ):
        u = get(f"https://rest.uniprot.org/uniprotkb/{acc}.json").json()
        if u["entryType"] == "Inactive":
            reason = u["inactiveReason"]
            emit(
                "UniProt inactive",
                acc,
                reason["inactiveReasonType"],
                reason["deletedReason"],
            )
            continue
        description = u["proteinDescription"]
        names = [
            n["fullName"]["value"]
            for n in [description.get("recommendedName", {})]
            + description.get("submissionNames", [])
            if n.get("fullName")
        ]
        loci = [
            n["value"]
            for g in u.get("genes", [])
            for key in ("orderedLocusNames", "orfNames")
            for n in g.get(key, [])
        ]
        emit(
            "UniProt",
            acc,
            u["organism"]["scientificName"],
            "length",
            u["sequence"]["length"],
            "name",
            "|".join(names) or "none",
            "locus",
            "|".join(loci) or "none",
        )
        refs = u["uniProtKBCrossReferences"]
        emit(
            "InterPro domains",
            acc,
            "|".join(sorted(t["id"] for t in refs if t["database"] == "InterPro")),
        )
        if acc in ("Q9H2W6", "P36528", "Q57X87"):
            for ref in refs:
                if ref["database"] == "FunFam":
                    emit("FunFam", acc, ref["id"])
                elif ref["database"] == "SGD":
                    emit("SGD", acc, ref["id"])
                elif ref["database"] == "Ensembl":
                    for prop in ref.get("properties", []):
                        if prop["key"] == "ProteinId":
                            emit("Ensembl", acc, prop["value"])
    for table in ("interpro2go", "uniprotkb_sl2go"):
        lines = get(
            "https://current.geneontology.org/ontology/external2go/" + table
        ).text.splitlines()
        for s in lines:
            if s.startswith(("InterPro:IPR040008 ", "UniProtKB-SubCell:SL-0173 ")):
                print(s)
    entry = ET.fromstring(
        get("https://www.proteinatlas.org/ENSG00000259494.xml").content
    ).find(".//entry")
    expr = entry.find("cellExpression")
    emit(
        "HPA",
        "MRPL46",
        expr.findtext("summary"),
        "gene IF reliability",
        expr.findtext("verification"),
    )
    for ab in entry.findall("antibody[@id]"):
        for data in ab.findall("cellExpression/subAssay/data"):
            emit(
                "HPA antibody",
                ab.get("id"),
                data.findtext("cellLine"),
                ",".join(x.text for x in data.findall("location")),
            )


if __name__ == "__main__":
    main()
