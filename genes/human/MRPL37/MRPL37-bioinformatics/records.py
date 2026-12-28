"""Extract UniProt, ENA, InterPro, HPA and ontology mapping records used for mL37."""

import requests
from Bio import SeqIO
from io import StringIO


def get(url):
    r = requests.get(url, timeout=45)
    r.raise_for_status()
    return r


def emit(*args):
    print(*args, sep="\t")


def main():
    accessions = (
        "Q9BZE1",
        "S4R369",
        "A6NHR2",
        "H0Y4J2",
        "A0A287BIV6",
        "Q5ZI69",
        "A0A8V0ZXG4",
        "A7S9U0",
        "A7S9U2",
        "A7SD45",
        "B3RIT1",
        "B3S7G0",
    )
    entries = {
        a: get(f"https://rest.uniprot.org/uniprotkb/{a}.json").json()
        for a in accessions
    }
    canonical = entries["Q9BZE1"]["sequence"]["value"]
    for a, record in entries.items():
        seq = record["sequence"]["value"]
        emit(
            "UniProt",
            a,
            "length",
            len(seq),
            "protein existence",
            record["proteinExistence"],
        )
        for ref in record["uniProtKBCrossReferences"]:
            if ref["database"] in ("PANTHER", "RefSeq", "InterPro", "GeneID", "EMBL"):
                emit(
                    "UniProt",
                    a,
                    ref["database"],
                    ref["id"],
                    *(
                        v["value"]
                        for v in ref.get("properties", [])
                        if v["value"] != "-"
                    ),
                )
        for feat in record.get("features", []):
            if feat["type"] == "Non-terminal residue":
                emit(
                    "UniProt",
                    a,
                    feat["type"],
                    feat["location"]["start"]["value"],
                    feat["location"]["end"]["value"],
                )
        if a in accessions[:4]:
            peptide = "DPLPTIASREEIEATK"
            start = seq.index(peptide) + 1
            emit("UniProt", a, "DPLPTIASREEIEATK", start, start + len(peptide) - 1)
    alt = entries["S4R369"]["sequence"]["value"]
    prefix = next(i for i, (a, b) in enumerate(zip(canonical, alt)) if a != b)
    emit("UniProt", "Q9BZE1", "S4R369", "identical N-terminal residues", prefix)
    chicken = entries["A0A8V0ZXG4"]["sequence"]["value"]
    short = entries["Q5ZI69"]["sequence"]["value"]
    emit(
        "UniProt",
        "Q5ZI69",
        "exact sequence in A0A8V0ZXG4",
        chicken.index(short) + 1,
        chicken.index(short) + len(short),
    )
    ena = get("https://www.ebi.ac.uk/ena/browser/api/embl/AB051344").text
    rec = SeqIO.read(StringIO(ena), "embl")
    cds = next(v.qualifiers for v in rec.features if v.type == "CDS")
    peptide = cds["translation"][0]
    start = canonical.index(peptide) + 1
    emit(
        "ENA",
        rec.id,
        cds["protein_id"][0],
        cds["product"][0],
        peptide,
        f"Q9BZE1 residues {start}-{start + len(peptide) - 1}",
        "PMID:"
        + str(next(r.pubmed_id for r in rec.annotations["references"] if r.pubmed_id)),
    )
    for accession in ("EDO39570.1", "EDO39571.1", "EDO38360.1"):
        url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
        response = requests.get(
            url,
            params={
                "db": "protein",
                "id": accession,
                "rettype": "gb",
                "retmode": "text",
            },
            timeout=40,
        )
        response.raise_for_status()
        prot = SeqIO.read(StringIO(response.text), "genbank")
        feature = next(ft for ft in prot.features if ft.type == "CDS")
        emit("GenBank", prot.id, "coded_by", *feature.qualifiers["coded_by"])
    hpa = get("https://www.proteinatlas.org/ENSG00000116221.json").json()
    emit(
        "HPA",
        "ENSG00000116221",
        hpa["Gene"],
        "main location",
        ",".join(hpa["Subcellular main location"]),
        "IF reliability",
        hpa["Reliability (IF)"],
    )
    for source in ("interpro2go", "uniprotkb_sl2go"):
        url = "https://current.geneontology.org/ontology/external2go/" + source
        for line in get(url).text.splitlines():
            if line.startswith(("InterPro:IPR010793 ", "UniProtKB-SubCell:SL-0173 ")):
                print(line)


if __name__ == "__main__":
    main()
