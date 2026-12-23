"""Pairwise identity of the five Populus trichocarpa METK proteins and their ISS donor.

Each of the five poplar reviews accepts an ISS row (GO_REF:0000024) transferred from
Catharanthus roseus SAMS1 (Q96551), the entry UniProt cites on this record's FUNCTION,
CATALYTIC ACTIVITY and COFACTOR lines. The reviews state how close each protein is to
that donor; this script is where those numbers come from.

Method: global Needleman-Wunsch alignment (BLOSUM62, gap open -11, gap extend -1, end
gaps free), standard library only. Percent identity is identities over the length of the
LONGER sequence, so a short or gappy alignment cannot inflate it. The aligned-columns
figure is reported alongside but is not the denominator. Sequences are fetched from
UniProt at run time and are not committed.

Usage: python3 pairwise_identity.py > identity.tsv
"""
import sys
import urllib.request
from itertools import combinations

FASTA = "https://rest.uniprot.org/uniprotkb/{}.fasta"
POPLAR = {"METK1": "A9P822", "METK2": "A9PDZ7", "METK3": "A9PEK8",
          "METK4": "A9PHC5", "METK5": "A9PHE9"}
OTHERS = {"CATRO_SAMS1 (ISS donor)": "Q96551", "ARATH_SAM1": "P23686",
          "ARATH_SAM2": "P17562", "ARATH_METK3": "Q9SJL8", "ARATH_METK4": "Q9LUT2"}

# BLOSUM62, as the 20 standard residues in this order.
AA = "ARNDCQEGHILKMFPSTWYV"
B62 = """ 4 -1 -2 -2  0 -1 -1  0 -2 -1 -1 -1 -1 -2 -1  1  0 -3 -2  0
-1  5  0 -2 -3  1  0 -2  0 -3 -2  2 -1 -3 -2 -1 -1 -3 -2 -3
-2  0  6  1 -3  0  0  0  1 -3 -3  0 -2 -3 -2  1  0 -4 -2 -3
-2 -2  1  6 -3  0  2 -1 -1 -3 -4 -1 -3 -3 -1  0 -1 -4 -3 -3
 0 -3 -3 -3  9 -3 -4 -3 -3 -1 -1 -3 -1 -2 -3 -1 -1 -2 -2 -1
-1  1  0  0 -3  5  2 -2  0 -3 -2  1  0 -3 -1  0 -1 -2 -1 -2
-1  0  0  2 -4  2  5 -2  0 -3 -3  1 -2 -3 -1  0 -1 -3 -2 -2
 0 -2  0 -1 -3 -2 -2  6 -2 -4 -4 -2 -3 -3 -2  0 -2 -2 -3 -3
-2  0  1 -1 -3  0  0 -2  8 -3 -3 -1 -2 -1 -2 -1 -2 -2  2 -3
-1 -3 -3 -3 -1 -3 -3 -4 -3  4  2 -3  1  0 -3 -2 -1 -3 -1  3
-1 -2 -3 -4 -1 -2 -3 -4 -3  2  4 -2  2  0 -3 -2 -1 -2 -1  1
-1  2  0 -1 -3  1  1 -2 -1 -3 -2  5 -1 -3 -1  0 -1 -3 -2 -2
-1 -1 -2 -3 -1  0 -2 -3 -2  1  2 -1  5  0 -2 -1 -1 -1 -1  1
-2 -3 -3 -3 -2 -3 -3 -3 -1  0  0 -3  0  6 -4 -2 -2  1  3 -1
-1 -2 -2 -1 -3 -1 -1 -2 -2 -3 -3 -1 -2 -4  7 -1 -1 -4 -3 -2
 1 -1  1  0 -1  0  0  0 -1 -2 -2  0 -1 -2 -1  4  1 -3 -2 -2
 0 -1  0 -1 -1 -1 -1 -2 -2 -1 -1 -1 -1 -2 -1  1  5 -2 -2  0
-3 -3 -4 -4 -2 -2 -3 -2 -2 -3 -2 -3 -1  1 -4 -3 -2 11  2 -3
-2 -2 -2 -3 -2 -1 -2 -3  2 -1 -1 -2 -1  3 -3 -2 -2  2  7 -1
 0 -3 -3 -3 -1 -2 -2 -3 -3  3  1 -2  1 -1 -2 -2  0 -3 -1  4"""


def _matrix():
    rows = [[int(v) for v in line.split()] for line in B62.strip().splitlines()]
    assert len(rows) == 20 and all(len(r) == 20 for r in rows), "BLOSUM62 must be 20x20"
    assert all(rows[i][j] == rows[j][i] for i in range(20) for j in range(20)), "not symmetric"
    return {(a, b): rows[i][j] for i, a in enumerate(AA) for j, b in enumerate(AA)}


SCORE = _matrix()
GAP_OPEN, GAP_EXTEND = -11, -1


def fetch(accession: str) -> str:
    with urllib.request.urlopen(FASTA.format(accession), timeout=120) as fh:
        text = fh.read().decode()
    return "".join(text.split("\n")[1:]).strip().upper()


def identity(a: str, b: str) -> tuple[int, int, float]:
    """Global affine-gap alignment with free end gaps; returns identities, columns, percent."""
    n, m = len(a), len(b)
    neg = float("-inf")
    # M: match state, X: gap in b, Y: gap in a. End gaps are free, so row/col 0 start at 0.
    M = [[neg] * (m + 1) for _ in range(n + 1)]
    X = [[neg] * (m + 1) for _ in range(n + 1)]
    Y = [[neg] * (m + 1) for _ in range(n + 1)]
    P = [[0] * (m + 1) for _ in range(n + 1)]
    M[0][0] = 0
    for i in range(1, n + 1):
        X[i][0] = 0
    for j in range(1, m + 1):
        Y[0][j] = 0
    for i in range(1, n + 1):
        ai = a[i - 1]
        for j in range(1, m + 1):
            s = SCORE.get((ai, b[j - 1]), -4)
            best = max(M[i - 1][j - 1], X[i - 1][j - 1], Y[i - 1][j - 1])
            M[i][j] = best + s
            last_col, last_row = j == m, i == n
            X[i][j] = max(M[i - 1][j] + (0 if last_col else GAP_OPEN),
                          X[i - 1][j] + (0 if last_col else GAP_EXTEND))
            Y[i][j] = max(M[i][j - 1] + (0 if last_row else GAP_OPEN),
                          Y[i][j - 1] + (0 if last_row else GAP_EXTEND))
            P[i][j] = max(range(3), key=lambda k: (M, X, Y)[k][i][j])
    i, j, ident, cols = n, m, 0, 0
    state = max(range(3), key=lambda k: (M, X, Y)[k][n][m])
    while i > 0 and j > 0:
        if state == 0:
            ident += a[i - 1] == b[j - 1]
            cols += 1
            state = P[i - 1][j - 1] if i > 1 and j > 1 else 0
            i, j = i - 1, j - 1
        elif state == 1:
            if X[i][j] != X[i - 1][j] + (0 if j == m else GAP_EXTEND):
                state = 0
            i -= 1
        else:
            if Y[i][j] != Y[i][j - 1] + (0 if i == n else GAP_EXTEND):
                state = 0
            j -= 1
    return ident, cols, 100.0 * ident / max(n, m)


def main() -> None:
    seqs = {name: fetch(acc) for name, acc in {**POPLAR, **OTHERS}.items()}
    print("## Lengths")
    print("protein\taccession\tlength")
    for name, acc in {**POPLAR, **OTHERS}.items():
        print(name, acc, len(seqs[name]), sep="\t")
    print("\n## Pairwise identity")
    print("# percent_identity = identities / longer_length, so each row reconciles from its own")
    print("# numbers. aligned_columns is the number of match-state columns in the alignment and")
    print("# is NOT the denominator: it excludes gapped positions, so dividing by it overstates.")
    print("protein_a\tprotein_b\tidentities\taligned_columns\tlonger_length\tpercent_identity")
    for x, y in combinations(seqs, 2):
        ident, cols, pct = identity(seqs[x], seqs[y])
        longer = max(len(seqs[x]), len(seqs[y]))
        assert abs(100.0 * ident / longer - pct) < 0.05, "percent must be over the longer length"
        print(x, y, ident, cols, longer, f"{pct:.1f}", sep="\t")


if __name__ == "__main__":
    sys.exit(main())
