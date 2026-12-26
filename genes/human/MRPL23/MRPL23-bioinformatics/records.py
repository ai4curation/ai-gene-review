"""Extract source records for the protein forms and domain mappings of uL23m."""

from io import StringIO
import re
import requests
from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

HUMAN = "Q16540"
PLANT = "Q9SMR5"
BRASSICA = ("A0A078JF07", "A0A078H2H5", "A0A3P6AJG7")
LEGUMES = ("K7KQY3", "K7L6H3", "A0A072TVE0")
REFSEQ = (
    "NP_066957.3",
    "NP_001387101.1",
    "NP_001387103.1",
    "NP_001387105.1",
    "NP_001387108.1",
    "NP_001387111.1",
)


def get(url, **params):
    r = requests.get(url, params=params, timeout=45)
    r.raise_for_status()
    return r


def emit(*cols):
    print(*cols, sep="\t")


def main():
    seqs = {}
    for acc in (HUMAN, "P32387", PLANT, *BRASSICA, *LEGUMES):
        d = get(f"https://rest.uniprot.org/uniprotkb/{acc}.json").json()
        seqs[acc] = d["sequence"]["value"]
        emit("UniProt", acc, d["organism"]["scientificName"], "length", len(seqs[acc]))
        for ref in d["uniProtKBCrossReferences"]:
            if ref["database"] in ("GeneID", "InterPro", "PANTHER", "SGD"):
                emit("UniProt", acc, ref["database"], ref["id"])
    aligner = Align.PairwiseAligner()
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -12
    aligner.extend_gap_score = -1
    for acc in BRASSICA:
        aln = aligner.align(seqs[PLANT], seqs[acc])[0]
        emit(
            "global alignment",
            PLANT,
            acc,
            "identical residues",
            aln.counts().identities,
            "columns",
            aln.length,
        )
    for accession in ("U26596", "Z49254"):
        d = SeqIO.read(
            StringIO(
                get("https://www.ebi.ac.uk/ena/browser/api/embl/" + accession).text
            ),
            "embl",
        )
        cds = next(v.qualifiers for v in d.features if v.type == "CDS")
        pmids = [ref.pubmed_id for ref in d.annotations["references"] if ref.pubmed_id]
        emit(
            "ENA",
            d.id,
            cds["protein_id"][0],
            cds.get("product", [""])[0],
            f"matches full {HUMAN}",
            cds["translation"][0] == seqs[HUMAN],
            *["PMID:" + n for n in pmids],
        )
    result = get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
        db="protein",
        id=",".join(REFSEQ),
        rettype="fasta",
        retmode="text",
    )
    records = {
        rec.id: str(rec.seq) for rec in SeqIO.parse(StringIO(result.text), "fasta")
    }
    assert set(records) == set(REFSEQ)
    for acc in REFSEQ:
        seq = records[acc]
        start = seq.index(seqs[HUMAN][69:81]) + 1
        offset = seqs[HUMAN].find(seq)
        prefix = next(
            (i for i, (a, b) in enumerate(zip(seqs[HUMAN], seq)) if a != b),
            min(len(seq), len(seqs[HUMAN])),
        )
        emit(
            "RefSeq",
            acc,
            "length",
            len(seq),
            "common N-terminal residues",
            prefix,
            "full match in Q16540",
            f"{offset + 1}-{offset + len(seq)}" if offset >= 0 else "none",
            "TRVQHGSNKRRD",
            f"{start}-{start + 11}",
        )
    hpa = get("https://www.proteinatlas.org/ENSG00000214026.json").json()
    emit(
        "HPA",
        hpa["Gene"],
        "main location",
        ", ".join(hpa["Subcellular main location"]),
        "gene IF reliability",
        hpa["Reliability (IF)"],
    )
    for signature in ("IPR012678", "IPR013025"):
        d = get(
            "https://www.ebi.ac.uk/interpro/api/entry/interpro/" + signature + "/"
        ).json()["metadata"]
        emit("InterPro", signature, "name", d["name"]["name"])
        for desc in d["description"]:
            txt = re.sub("<[^>]+>", "", desc["text"])
            if txt.startswith(
                (
                    "This entry represents the large ribosomal subunit protein uL23,",
                    "Ribosomal proteins uL23, eL15 and eS24 share a common core",
                )
            ):
                emit("InterPro", signature, "description", txt)
    for mapping in ("interpro2go", "uniprotkb_sl2go"):
        text = get(
            "https://current.geneontology.org/ontology/external2go/" + mapping
        ).text
        for line in text.splitlines():
            if line.startswith(
                (
                    "InterPro:IPR012678 ",
                    "InterPro:IPR013025 ",
                    "UniProtKB-SubCell:SL-0173 ",
                )
            ):
                print(line)


if __name__ == "__main__":
    main()
