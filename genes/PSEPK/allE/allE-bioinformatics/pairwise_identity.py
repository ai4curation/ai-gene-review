"""Global pairwise identity between UniProt sequences (BLOSUM62, gap -10/-0.5).

Usage: uv run python pairwise_identity.py ACC1:ACC2 [ACC3:ACC4 ...]
Fetches FASTA from rest.uniprot.org. Identity is reported over the
shorter sequence and over aligned columns.
"""
import sys
import urllib.request

from Bio import Align
from Bio.Align import substitution_matrices


def fetch(acc: str) -> str:
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.fasta"
    with urllib.request.urlopen(url, timeout=60) as fh:
        lines = fh.read().decode().splitlines()
    return "".join(line for line in lines if not line.startswith(">"))


def main(pairs: list[str]) -> None:
    aligner = Align.PairwiseAligner()
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    aligner.mode = "global"
    print("query\tsubject\tlen_q\tlen_s\tidentical\taligned_cols\tpct_id_shorter\tpct_id_aligned")
    for pair in pairs:
        a, b = pair.split(":")
        s1, s2 = fetch(a), fetch(b)
        aln = aligner.align(s1, s2)[0]
        ident = cols = 0
        for (i0, i1), (j0, j1) in zip(*aln.aligned):
            for k in range(i1 - i0):
                cols += 1
                ident += s1[i0 + k] == s2[j0 + k]
        print(
            f"{a}\t{b}\t{len(s1)}\t{len(s2)}\t{ident}\t{cols}\t"
            f"{100 * ident / min(len(s1), len(s2)):.1f}\t{100 * ident / cols:.1f}"
        )


if __name__ == "__main__":
    main(sys.argv[1:])
