"""Compare the 118-mer in the plant mitoribosome with the RefSeq mitochondrial 5S gene."""

from io import StringIO
from Bio import SeqIO
from Bio.Align import PairwiseAligner
import requests


def fetch(url, **params):
    r = requests.get(url, params=params or None, timeout=45)
    r.raise_for_status()
    return r


genome = SeqIO.read(
    StringIO(
        fetch(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
            db="nuccore",
            id="NC_016118.1",
            rettype="gb",
            retmode="text",
        ).text
    ),
    "genbank",
)
(rrn5,) = [
    f
    for f in genome.features
    if f.type == "rRNA" and f.qualifiers.get("product") == ["5S ribosomal RNA"]
]
reference = str(rrn5.extract(genome.seq))
molecules = fetch("https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/6xyw").json()[
    "6xyw"
]
(chain,) = [
    x
    for x in molecules
    if x["molecule_type"] == "polyribonucleotide" and "3" in x["in_chains"]
]
entity = fetch(
    "https://data.rcsb.org/rest/v1/core/polymer_entity/6XYW/" + str(chain["entity_id"])
).json()
query = entity["entity_poly"]["pdbx_seq_one_letter_code_can"].replace("U", "T")
align = PairwiseAligner(
    mode="global",
    match_score=2,
    mismatch_score=-2,
    open_gap_score=-4,
    extend_gap_score=-1,
)
best = align.align(reference, query)[0]
counts = best.counts()
print(
    "RefSeq",
    genome.id,
    genome.description,
    "5S ribosomal RNA",
    str(rrn5.location),
    len(reference),
    "nt",
    sep="\t",
)
print(
    "6XYW",
    "chain 3",
    "entity " + str(chain["entity_id"]),
    chain["molecule_name"][0],
    str(len(query)) + " nt",
    "vs " + genome.id + " 5S rRNA",
    f"{counts.identities} identities",
    f"{counts.mismatches} mismatches",
    f"{counts.gaps} gap positions",
    sep="\t",
)
