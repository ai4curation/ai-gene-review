"""Does the lost DxD motif of S. pombe pvg2 hold in its orthologs?

Usage: uv run python issues/go-annotation/6753/analysis/pvg2_orthologs.py > .../pvg2_orthologs.tsv
Fetches every UniProtKB member of PTHR32385 in the family Schizosaccharomycetaceae (taxon
4894), aligns each globally (BLOSUM62, 11/1) with the four S. pombe members, assigns it to
the most identical one, and reads the residues aligned to that member's motif block.
The blocks are located by pattern (GGxYxDxD) in imt1-3 and are 199-206 in pvg2.
"""
import re

import requests
from Bio import Align
from Bio.Align import substitution_matrices

POMBE = {"O14084": "imt1", "Q9UT67": "imt2", "Q10323": "imt3", "O14001": "pvg2"}
PVG2_BLOCK_START = 199  # aligned to the imt block in dxd_motif.tsv (second D column = S206)

response = requests.get(
    "https://rest.uniprot.org/uniprotkb/search",
    params={
        "query": "(xref:panther-PTHR32385) AND (taxonomy_id:4894)",
        "fields": "accession,organism_name,sequence",
        "format": "json",
        "size": 500,
    },
    timeout=60,
)
response.raise_for_status()
members = {
    r["primaryAccession"]: (r["organism"]["scientificName"].split(" (")[0], r["sequence"]["value"])
    for r in response.json()["results"]
}
aligner = Align.PairwiseAligner(
    substitution_matrix=substitution_matrices.load("BLOSUM62"), open_gap_score=-11, extend_gap_score=-1
)


def block_start(accession: str) -> int:
    if accession == "O14001":
        return PVG2_BLOCK_START
    found = list(re.finditer(r"GG.Y.D.D", members[accession][1]))
    assert len(found) == 1, f"{accession}: {len(found)} motif blocks"
    return found[0].start() + 1


print("accession\torganism\tclosest_pombe_member\tidentity_pct\tmotif_block\tDxD")
for accession, (organism, sequence) in sorted(members.items(), key=lambda kv: (kv[1][0], kv[0])):
    scored = []
    for reference, symbol in POMBE.items():
        alignment = aligner.align(members[reference][1], sequence)[0]
        counts = alignment.counts()
        identity = 100 * counts.identities / (counts.identities + counts.mismatches)
        scored.append((identity, symbol, reference, alignment))
    identity, symbol, reference, alignment = max(scored, key=lambda s: s[0])
    start = block_start(reference)
    to_query = {t: q for t, q in zip(*alignment.indices) if t >= 0}
    block = "".join(
        sequence[to_query[p - 1]] if to_query[p - 1] >= 0 else "-" for p in range(start, start + 8)
    )
    print(accession, organism, symbol, f"{identity:.0f}", block, block[5] == "D" and block[7] == "D", sep="\t")
