"""Retrieve the source protein, coding-sequence, domain and mapping records for uL24."""

from io import StringIO

import requests
from Bio import Align, SeqIO

ACCESSIONS = (
    "Q96A35",
    "P36534",
    "Q57ZE0",
    "Q7RXU7",
    "P60624",
    "Q9LT09",
    "P92959",
    "P27683",
    "A8J9D9",
    "A0A2K3DJU3",
    "P73309",
    "Q2RAS9",
    "Q2QY18",
    "Q653V9",
    "A0A022R0X7",
    "A0A022R448",
    "A0A078IVM9",
    "M4EJQ1",
)


def emit(*fields):
    print(*fields, sep="\t")


def get(url, **params):
    response = requests.get(url, params=params, timeout=45)
    response.raise_for_status()
    return response


def fasta(accession):
    text = get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
        db="protein",
        id=accession,
        rettype="fasta",
        retmode="text",
    ).text
    return str(SeqIO.read(StringIO(text), "fasta").seq)


def main():
    seq = {}
    for accession in ACCESSIONS:
        record = get(f"https://rest.uniprot.org/uniprotkb/{accession}.json").json()
        seq[accession] = record["sequence"]["value"]
        emit(
            "UniProt",
            accession,
            record["organism"]["scientificName"],
            "length",
            len(seq[accession]),
            record.get("proteinDescription", {}).get("flag", "complete record"),
        )
        for gene in record.get("genes", []):
            for key in ("geneName", "orderedLocusNames", "orfNames"):
                names = gene.get(key, [])
                for name in [names] if isinstance(names, dict) else names:
                    emit("UniProt", accession, key, name["value"])
        for ref in record["uniProtKBCrossReferences"]:
            if ref["database"] in (
                "InterPro",
                "PANTHER",
                "GeneID",
                "SGD",
                "EMBL",
                "EnsemblPlants",
            ):
                props = [
                    x["value"]
                    for x in ref.get("properties", [])
                    if x["key"] == "ProteinId"
                ]
                emit("UniProt", accession, ref["database"], ref["id"], *props)
    aligner = Align.PairwiseAligner()
    aligner.match_score = 2
    aligner.mismatch_score = -2
    aligner.open_gap_score = -9
    aligner.extend_gap_score = -1
    for a, b in (("Q2RAS9", "Q2QY18"), ("Q2RAS9", "Q9LT09"), ("Q2QY18", "Q9LT09")):
        aln = aligner.align(seq[a], seq[b])[0]
        emit(
            "global alignment",
            a,
            b,
            "identical residues",
            aln.counts().identities,
            "aligned residues",
            aln.counts().identities + aln.counts().mismatches,
        )
    for protein in ("NP_078816.2", "NP_663781.1"):
        ref = fasta(protein)
        emit(
            "RefSeq",
            protein,
            "length",
            len(ref),
            "full Q96A35 match",
            ref == seq["Q96A35"],
        )
    record = SeqIO.read(
        StringIO(get("https://www.ebi.ac.uk/ena/browser/api/embl/AB051341").text),
        "embl",
    )
    cds = next(v.qualifiers for v in record.features if v.type == "CDS")
    start = seq["Q96A35"].index(cds["translation"][0]) + 1
    emit(
        "ENA",
        record.id,
        cds["protein_id"][0],
        "Q96A35 interval",
        f"{start}-{start + len(cds['translation'][0]) - 1}",
        *[
            "PMID:" + v.pubmed_id
            for v in record.annotations["references"]
            if v.pubmed_id
        ],
    )
    for protein in ("EYU33589.1", "EYU33590.1"):
        text = get(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
            db="protein",
            id=protein,
            rettype="gb",
            retmode="text",
        ).text
        record = SeqIO.read(StringIO(text), "genbank")
        feat = next(v for v in record.features if "coded_by" in v.qualifiers)
        emit(
            "GenBank",
            record.id,
            feat.qualifiers["coded_by"][0],
            "length",
            len(record.seq),
        )
    tryp = get("https://www.tryptag.org/database/Tb927.3.1710.json").json()
    for end in ("n", "c"):
        for loc in (tryp.get(end) or {}).get("localisation", []):
            emit(
                "TrypTag",
                tryp["id"],
                end.upper() + "-terminal tag",
                loc["localisation"],
            )
    signatures = ("IPR003256", "IPR005825", "IPR041988")
    for signature in signatures:
        entry = get(
            "https://www.ebi.ac.uk/interpro/api/entry/interpro/" + signature.lower()
        ).json()["metadata"]
        emit("InterPro", signature, "name", entry["name"]["name"])
    for table in ("interpro2go", "uniprotkb_sl2go"):
        txt = get("https://current.geneontology.org/ontology/external2go/" + table).text
        for line in txt.splitlines():
            if line.startswith(
                tuple("InterPro:" + tag + " " for tag in signatures)
                + ("UniProtKB-SubCell:SL-0173 ",)
            ):
                print(line)


if __name__ == "__main__":
    main()
