"""Align the original human LIP2 cDNA translation with canonical MRPL17."""

from io import StringIO
import requests
from Bio import Align, SeqIO


def get(url):
    result = requests.get(url, timeout=60)
    result.raise_for_status()
    return result


record = SeqIO.read(
    StringIO(get("https://www.ebi.ac.uk/ena/browser/api/embl/AF141338").text), "embl"
)
(cds,) = [feature for feature in record.features if feature.type == "CDS"]
(protein_id,) = cds.qualifiers["protein_id"]
(prey,) = cds.qualifiers["translation"]
accession = "Q9NRX2"
canonical = get(f"https://rest.uniprot.org/uniprotkb/{accession}.json").json()
aligner = Align.PairwiseAligner(
    mode="local",
    match_score=2,
    mismatch_score=-2,
    open_gap_score=-8,
    extend_gap_score=-1,
)
match = aligner.align(canonical["sequence"]["value"], prey)[0]
counts = match.counts()
target, query = match.coordinates
print(
    "ENA",
    record.id,
    protein_id,
    len(prey),
    "canonical",
    accession,
    len(canonical["sequence"]["value"]),
    f"clone {query[0] + 1}-{query[-1]}",
    f"canonical {target[0] + 1}-{target[-1]}",
    f"identities={counts.identities}",
    f"mismatches={counts.mismatches}",
    f"gaps={counts.gaps}",
    sep="\t",
)


# The MitoCoP gene worksheet lists this additional sequence in a separate group.
alternative = get("https://rest.uniprot.org/uniprotkb/E9PKV2.json").json()
protein = alternative["sequence"]["value"]
aligned = aligner.align(canonical["sequence"]["value"], protein)[0]
spans = []
for (left, right), (start, end) in zip(*aligned.aligned):
    assert canonical["sequence"]["value"][left:right] == protein[start:end]
    spans.append(f"{left + 1}-{right}")
print(
    "UniProtKB",
    alternative["primaryAccession"],
    len(protein),
    "aligned to",
    accession,
    "identical canonical spans",
    ", ".join(spans),
    sep="\t",
)
