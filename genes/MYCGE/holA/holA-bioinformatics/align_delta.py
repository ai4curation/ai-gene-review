"""Pairwise comparison of M. genitalium MG315 (HolA, Q49416) with characterized delta subunits.

Downloads the sequences from UniProt REST, runs a local Smith-Waterman alignment
(BLOSUM62, gap open -11, extend -1) of MG315 against each comparator, and reports
identity over aligned columns, the MG315 span covered, and a z-score of the
alignment score against 200 shuffled versions of the comparator sequence.

Run from the repository root with the shared environment, e.g.:
    python genes/MYCGE/holA/holA-bioinformatics/align_delta.py
"""

import random
import statistics
import urllib.request

from Bio.Align import PairwiseAligner, substitution_matrices

QUERY = ("Q49416", "M. genitalium MG315 HolA")
COMPARATORS = [
    ("Q50362", "M. pneumoniae MPN450 HolA"),
    ("P54459", "B. subtilis HolA (characterized delta)"),
    ("P28630", "E. coli HolA (characterized delta)"),
    ("P47253", "M. genitalium MG007 (delta-prime candidate, negative control for family)"),
]


def fetch(acc: str) -> str:
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.fasta"
    with urllib.request.urlopen(url, timeout=60) as fh:
        lines = fh.read().decode().splitlines()
    return "".join(line.strip() for line in lines if not line.startswith(">"))


def main() -> None:
    aligner = PairwiseAligner()
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -11
    aligner.extend_gap_score = -1
    aligner.mode = "local"

    pairs_to_run = [(QUERY, c) for c in COMPARATORS]
    # Reference pair: how similar are two experimentally characterized delta subunits?
    pairs_to_run.append((("P54459", "B. subtilis HolA"), ("P28630", "E. coli HolA (reference pair)")))
    for (qacc, qname), (acc, name) in pairs_to_run:
        q = fetch(qacc)
        print(f"query {qacc} {qname} length {len(q)}")
        s = fetch(acc)
        aln = aligner.align(q, s)[0]
        pairs = [
            (i, j)
            for (a1, a2), (b1, b2) in zip(*aln.aligned)
            for i, j in zip(range(a1, a2), range(b1, b2))
        ]
        ident = sum(q[i] == s[j] for i, j in pairs)
        shuffled = []
        for k in range(200):
            letters = list(s)
            random.Random(k).shuffle(letters)
            shuffled.append(aligner.score(q, "".join(letters)))
        z = (aln.score - statistics.mean(shuffled)) / statistics.stdev(shuffled)
        span = (pairs[0][0] + 1, pairs[-1][0] + 1) if pairs else (None, None)
        pct = 100 * ident / len(pairs) if pairs else 0
        print(
            f"{acc}\t{name}\tlength {len(s)}\tscore {aln.score:.0f}\t"
            f"identity {ident}/{len(pairs)} ({pct:.0f}%)\tquery span {span[0]}-{span[1]}\tz {z:.1f}"
        )


if __name__ == "__main__":
    main()
