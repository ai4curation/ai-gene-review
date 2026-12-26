"""Identify the published MRPL47 cDNA translations against the UniProt splice products."""

from io import StringIO
from Bio import SeqIO
from Bio.Align import PairwiseAligner
from structures import get

isoforms = {}
for n in (1, 2, 3):
    acc = "Q9HD33" if n == 1 else f"Q9HD33-{n}"
    fasta = get(f"https://rest.uniprot.org/uniprotkb/{acc}.fasta").text
    isoforms[n] = str(SeqIO.read(StringIO(fasta), "fasta").seq)

aligner = PairwiseAligner(
    mode="global",
    match_score=2,
    mismatch_score=-1,
    open_gap_score=-6,
    extend_gap_score=-1,
)
for acc in ("BC032522", "BC021575", "AF285120"):
    text = get("https://www.ebi.ac.uk/ena/browser/api/embl/" + acc).text
    rec = SeqIO.read(StringIO(text), "embl")
    (cds,) = [f for f in rec.features if f.type == "CDS"]
    seq = cds.qualifiers["translation"][0]
    ids = [f"Q9HD33-{n}" for n, value in isoforms.items() if value == seq]
    a = aligner.align(isoforms[1], seq)[0].counts()
    print(
        acc,
        rec.id,
        cds.qualifiers["protein_id"][0],
        "translation length",
        len(seq),
        "identical splice products",
        ",".join(ids) or "none",
        "canonical identities",
        a.identities,
        "paired",
        a.identities + a.mismatches,
        sep="\t",
    )
