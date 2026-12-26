"""Compare H. volcanii HMG-CoA synthase (HVO_2419, D4GWR6) with other archaeal,
bacterial and eukaryotic HMG-CoA synthases.

Fetches sequences from UniProt REST, makes global pairwise alignments (Biopython
PairwiseAligner, BLOSUM62, gap open -10, extend -0.5, free end gaps) and reports
percent identity over aligned columns, coverage of the query, and the query segments
(>= 15 residues) left unaligned to each comparator. Also reports the comparator residue
aligned with each of the query's three UniProt active-site residues.

Run:  python compare_hmgcs.py
Nothing is hardcoded; the output depends on the live UniProt sequences.
"""

from __future__ import annotations

import sys
import urllib.request

from Bio import Align
from Bio.Align import substitution_matrices

QUERY = ("D4GWR6", "H. volcanii HmgB (HVO_2419), recombinant enzyme characterised (PMID:23794621)")
COMPARATORS = [
    ("Q9HPJ0", "H. salinarum VNG_1615G (haloarchaeal ortholog; PANTHER tree leaf)"),
    ("A0A384E143", "M. thermolithotrophicus HMGCS (isolated in thiolase-DUF35-HMGCS complex, PMID:29531083)"),
    ("Q58941", "M. jannaschii MJ1546"),
    ("Q9UWU0", "S. solfataricus SSO0535"),
    ("Q9FD71", "E. faecalis MvaS (bacterial)"),
    ("Q01581", "Human HMGCS1"),
    ("P54839", "S. cerevisiae ERG13"),
]
QUERY_SITES = {83: "ACT_SITE proton donor/acceptor", 120: "ACT_SITE acyl-thioester intermediate",
               244: "ACT_SITE proton donor/acceptor"}


def fetch(acc: str) -> str:
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.fasta"
    with urllib.request.urlopen(url, timeout=60) as fh:
        lines = fh.read().decode().splitlines()
    return "".join(line.strip() for line in lines if not line.startswith(">"))


def aligner() -> Align.PairwiseAligner:
    al = Align.PairwiseAligner()
    al.mode = "global"
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al.open_gap_score = -10
    al.extend_gap_score = -0.5
    al.end_gap_score = 0
    return al


def main() -> int:
    al = aligner()
    q = fetch(QUERY[0])
    print(f"# Query {QUERY[0]} {QUERY[1]}: {len(q)} aa\n")
    print("| Comparator | Length | Identity (aligned cols) | Query coverage | Query segments unaligned (>=15 aa) | Residues at query 83/120/244 |")
    print("|---|---|---|---|---|---|")
    for acc, label in COMPARATORS:
        s = fetch(acc)
        aln = al.align(q, s)[0]
        qmap: dict[int, int] = {}
        for (a0, a1), (b0, b1) in zip(*aln.aligned):
            for i in range(a1 - a0):
                qmap[a0 + i + 1] = b0 + i + 1
        cols = len(qmap)
        ident = sum(q[p - 1] == s[qmap[p] - 1] for p in qmap)
        gaps = []
        start = None
        for p in range(1, len(q) + 2):
            if p <= len(q) and p not in qmap:
                start = start or p
            elif start:
                if p - start >= 15:
                    gaps.append(f"{start}-{p - 1}")
                start = None
        sites = "/".join(
            f"{s[qmap[p] - 1]}{qmap[p]}" if p in qmap else "-" for p in QUERY_SITES
        )
        print(
            f"| {acc} {label} | {len(s)} | {100.0 * ident / cols:.1f}% ({cols}) | "
            f"{100.0 * cols / len(q):.1f}% | {', '.join(gaps) or 'none'} | {sites} |"
        )
    print()
    print("Query residues at the UniProt active sites: " + ", ".join(
        f"{q[p - 1]}{p} ({lab})" for p, lab in QUERY_SITES.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
