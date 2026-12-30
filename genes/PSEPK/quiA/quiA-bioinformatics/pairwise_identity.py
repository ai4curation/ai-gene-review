#!/usr/bin/env python3
"""Pairwise global identity across the PTHR32303 SF4 reference set.

Question: does PP_3569 (Q88GZ6, substrate unassayed) sit closer to a
characterized quinate dehydrogenase or to a characterized quinoprotein glucose
dehydrogenase? A reciprocal pattern -- Q88GZ6 closest to the quinate enzymes and
its KT2440 paralogue Q88MX4 closest to the glucose enzymes -- would be evidence
for the substrate assignment that is independent of the submitter-supplied EC
number on the UniProt record.

Global (Needleman-Wunsch) alignment with BLOSUM62, gap open -11, gap extend -1,
which is the standard protein setting; identity is reported over aligned columns
excluding columns that are a gap in both sequences (there are none in a pairwise
global alignment) -- i.e. identities / alignment length.

Run from this directory, after fetch_sequences.py:

    uv run python pairwise_identity.py | tee pairwise_identity.out
"""

from __future__ import annotations

import itertools

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def identity(a: str, b: str) -> tuple[float, int, int]:
    """Return (percent identity, identities, alignment length) for two sequences."""
    aligner = Align.PairwiseAligner()
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -11.0
    aligner.extend_gap_score = -1.0
    aligner.mode = "global"
    aln = aligner.align(a, b)[0]
    top, bottom = aln[0], aln[1]
    same = sum(1 for x, y in zip(top, bottom) if x == y and x != "-")
    length = len(top)
    return 100.0 * same / length, same, length


def main() -> None:
    records = {r.id.split("|")[0]: str(r.seq) for r in SeqIO.parse("sequences.fasta", "fasta")}
    names = list(records)
    print(f"{len(names)} sequences: {', '.join(names)}\n")

    scores: dict[tuple[str, str], float] = {}
    for x, y in itertools.combinations(names, 2):
        pct, same, length = identity(records[x], records[y])
        scores[(x, y)] = scores[(y, x)] = pct
        print(f"{x:12s} vs {y:12s}  {pct:5.1f}% identity  ({same}/{length})")

    print("\nmatrix (% identity)")
    print(" " * 13 + "".join(f"{n:>13s}" for n in names))
    for x in names:
        row = "".join(
            f"{'    --   ':>13s}" if x == y else f"{scores[(x, y)]:13.1f}" for y in names
        )
        print(f"{x:13s}{row}")

    print("\nnearest characterized reference for each KT2440 paralogue")
    refs = {
        "ACIAD_quiA": "quinate/shikimate DH (EC 1.1.5.8, reviewed)",
        "XANAJ_qumA": "probable quinate DH (quinone), reviewed",
        "ECOLI_gcd": "quinoprotein glucose DH (EC 1.1.5.2, reviewed)",
    }
    for subject in ("PSEPK_quiA", "PSEPK_gcd"):
        ranked = sorted(refs, key=lambda r: -scores[(subject, r)])
        for rank, r in enumerate(ranked, 1):
            print(f"  {subject:12s} #{rank} {r:12s} {scores[(subject, r)]:5.1f}%  {refs[r]}")
        best, second = ranked[0], ranked[1]
        print(
            f"  -> {subject}: closest to {best} "
            f"({scores[(subject, best)]:.1f}% vs {scores[(subject, second)]:.1f}%, "
            f"margin {scores[(subject, best)] - scores[(subject, second)]:+.1f} points)\n"
        )


if __name__ == "__main__":
    main()
