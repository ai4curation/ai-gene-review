#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["biopython>=1.85", "requests>=2.31"]
# ///
"""Which Nicotiana attenuata protein is the closest relative of the characterised
nicotine-pathway BBLs of N. tabacum?

Takes every N. attenuata (taxid 49451) UniProtKB entry carrying the berberine
bridge enzyme C-terminal domain (InterPro:IPR012951) -- the signature that put
the five reviewed FOX candidates in PTHR32448 -- and ranks them by percent
identity to NtBBLa (F1T160), the paralog used as NicGS in the 2026 in vitro
reconstitution, and to NtBBLc1 (F1T161) and NtBBLd1 (A0A1S3YTK9).

Identity method is identical to bbl_orthology.py (global BLOSUM62 alignment,
terminal gaps excluded from the denominator); that method reproduces the 92.8%
NtBBLa/NtBBLb figure reported in PMID:42151135.

Run: uv run --script nicat_bbl_search.py > nicat_bbl_search.out
"""

from __future__ import annotations

from io import StringIO

import requests
from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices

QUERY = "taxonomy_id:49451 AND xref:interpro-IPR012951"
REFS = {
    "F1T160": "NtBBLa",
    "F1T161": "NtBBLc1",
    "A0A1S3YTK9": "NtBBLd1",
}
REVIEWED = {
    "A0A1J6JGR6": "FOX1_0",
    "A0A1J6KPK0": "FOX1_2",
    "A0A1J6KZ94": "FOX1_4",
    "A0A314LBC4": "FOX2_2",
    "A0A1J6KAK0": "FOX2_4",
}
MIN_LEN = 400  # skip obvious fragments


def fasta(acc: str) -> str:
    resp = requests.get(f"https://rest.uniprot.org/uniprotkb/{acc}.fasta", timeout=60)
    resp.raise_for_status()
    return str(next(SeqIO.parse(StringIO(resp.text), "fasta")).seq)


def aligner() -> PairwiseAligner:
    a = PairwiseAligner()
    a.substitution_matrix = substitution_matrices.load("BLOSUM62")
    a.open_gap_score = -11
    a.extend_gap_score = -1
    a.mode = "global"
    a.end_gap_score = 0.0
    return a


def identity(al: PairwiseAligner, a: str, b: str) -> float:
    aln = al.align(a, b)[0]
    top, bottom = aln[0], aln[1]
    start, end = 0, len(top)
    while start < end and (top[start] == "-" or bottom[start] == "-"):
        start += 1
    while end > start and (top[end - 1] == "-" or bottom[end - 1] == "-"):
        end -= 1
    span_t, span_b = top[start:end], bottom[start:end]
    ident = sum(1 for x, y in zip(span_t, span_b) if x == y and x != "-")
    return 100.0 * ident / max(1, len(span_t))


def main() -> int:
    url = (
        "https://rest.uniprot.org/uniprotkb/search?query="
        + requests.utils.quote(QUERY)
        + "&format=tsv&fields=accession,protein_name,gene_names,length&size=500"
    )
    rows = requests.get(url, timeout=120).text.strip().split("\n")
    header, body = rows[0], rows[1:]
    print(f"# UniProt query: {QUERY}")
    print(f"# {len(body)} N. attenuata entries returned")
    print(f"# fields: {header}")

    al = aligner()
    refseqs = {acc: fasta(acc) for acc in REFS}
    results = []
    for line in body:
        acc, name, genes, length = line.split("\t")
        if int(length) < MIN_LEN:
            print(f"# skipped fragment {acc} ({length} aa) {genes}")
            continue
        seq = fasta(acc)
        ids = {label: identity(al, refseqs[ref], seq) for ref, label in REFS.items()}
        results.append((max(ids.values()), acc, name, genes, int(length), ids))

    results.sort(reverse=True)
    print("\n## N. attenuata BBE-domain proteins ranked by identity to the tobacco BBLs")
    print("rank\taccession\tgene\tlen\t" + "\t".join(REFS.values()) + "\treviewed_here\tprotein_name")
    for i, (_, acc, name, genes, length, ids) in enumerate(results, start=1):
        flag = REVIEWED.get(acc, "-")
        cols = "\t".join(f"{ids[label]:.1f}" for label in REFS.values())
        print(f"{i}\t{acc}\t{genes}\t{length}\t{cols}\t{flag}\t{name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
