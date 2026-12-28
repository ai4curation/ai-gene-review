"""Retrieve the gene, mapping, localization and historical peptide records for mL40."""

import requests
from xml.etree import ElementTree as ET


def get(url, **params):
    r = requests.get(url, params=params or None, timeout=45)
    r.raise_for_status()
    return r


def emit(*parts):
    print(*parts, sep="\t")


def main():
    seq = {}
    for acc in ("Q9NQ50", "P83565", "Q9Z2Q5", "Q9M0V5", "F4JIM4", "M4DAJ3"):
        u = get(f"https://rest.uniprot.org/uniprotkb/{acc}.json").json()
        seq[acc] = u["sequence"]["value"]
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
            for n in g.get("orderedLocusNames", [])
        ]
        emit(
            "UniProt",
            acc,
            u["organism"]["scientificName"],
            "length",
            len(seq[acc]),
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
        if acc in ("Q9NQ50", "Q9Z2Q5"):
            for ref in refs:
                if ref["database"] == "FunFam":
                    emit("FunFam", acc, ref["id"])
                elif ref["database"] == "Ensembl":
                    for prop in ref.get("properties", []):
                        if prop["key"] == "ProteinId":
                            emit("Ensembl", acc, prop["value"])
    for table in ("interpro2go", "uniprotkb_sl2go"):
        lines = get(
            "https://current.geneontology.org/ontology/external2go/" + table
        ).text.splitlines()
        for s in lines:
            if s.startswith(("InterPro:IPR039145 ", "UniProtKB-SubCell:SL-0173 ")):
                print(s)
    entry = ET.fromstring(
        get("https://www.proteinatlas.org/ENSG00000185608.xml").content
    ).find(".//entry")
    expr = entry.find("cellExpression")
    emit(
        "HPA",
        "MRPL40",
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
    raw = get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
        db="protein",
        id="pir||S78412",
        rettype="fasta",
        retmode="text",
    ).text.splitlines()
    assert raw[0].startswith(">pir||S78412 ")
    peptide = "".join(raw[1:]).strip()
    emit("PIR", raw[0][1:], peptide)
    for acc in ("P83565", "Q9NQ50"):
        segment = seq[acc][46 : 46 + len(peptide)]
        differences = [
            str(i)
            for i, (a, b) in enumerate(zip(peptide, segment), 47)
            if a != "X" and a != b
        ]
        emit(
            "PIR S78412 comparison",
            acc,
            "47-75",
            segment,
            "assigned positions",
            sum(a != "X" for a in peptide),
            "mismatches at",
            ",".join(differences) or "none",
        )


if __name__ == "__main__":
    main()
