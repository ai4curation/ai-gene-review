"""Run from the repository root with uv run python <path-to-this-file>."""

import csv
from collections import Counter
from pathlib import Path

from Bio.Align import PairwiseAligner, substitution_matrices
from ai_gene_review.etl.panther_release import PantherRelease


def main():
    with Path(__file__).with_name("glurs.tsv").open() as table:
        rows = csv.DictReader((line for line in table if not line.startswith("#")), delimiter="\t")
        sequences = {row["Entry"]: row["Sequence"] for row in rows}

    release = PantherRelease()
    family = "PTHR43311"
    tree = release.tree(family)
    archived = release.sequences(family)
    tick = sequences["A0ACM8F1A0"]
    matrix = substitution_matrices.load("BLOSUM62")
    aligner = PairwiseAligner(mode="global", substitution_matrix=matrix, open_gap_score=-10, extend_gap_score=-0.5)
    counts = aligner.align(tick, sequences["Q5JPH6"])[0].counts()
    print(f"A0ACM8F1A0 and human EARS2 Q5JPH6 share {counts.identities} identities in "
          f"{counts.identities + counts.mismatches} residue-paired columns.")
    nterm = tick[:30]
    print(f"A0ACM8F1A0 residues 1-30 ({nterm}) contain "
          f"{sum(nterm.count(aa) for aa in 'KR')} Lys/Arg and {sum(nterm.count(aa) for aa in 'DE')} Asp/Glu.")
    for node in sorted(tree.nodes.values(), key=lambda n: n.an):
        if not node.long_id.startswith("IXOSC|"):
            continue
        other = archived[node.long_id]
        counts = aligner.align(tick, other)[0].counts()
        print(f"Against tick leaf {tree.ptn_of[node.an]} ({node.long_id}), A0ACM8F1A0 shares "
              f"{counts.identities} identities in {counts.identities + counts.mismatches} residue-paired columns.")
    print("Global BLOSUM62 alignments; numbering starts at the first residue of each UniProt sequence.")
    for a, pos, b in [("P27000", 358, "Q5JPH6"), ("Q5JPH6", 409, "A0ACM8F1A0"), ("P27000", 358, "A0ACM8F1A0")]:
        for opening, extension in [(-10, -0.5), (-12, -1), (-9, -1)]:
            aligner.open_gap_score, aligner.extend_gap_score = opening, extension
            alignments = aligner.align(sequences[a], sequences[b])
            mapped = Counter()
            for alignment in alignments:
                indices = alignment.indices
                column = list(indices[0]).index(pos - 1)
                index = int(indices[1, column])
                residue = f"{sequences[b][index]}{index + 1}" if index >= 0 else "gap"
                mapped[residue] += 1
            totals = ", ".join(f"{residue}: {count}" for residue, count in sorted(mapped.items()))
            print(f"{a} {sequences[a][pos - 1]}{pos} to {b}, gap scores {opening:g}/{extension:g}: "
                  f"{len(alignments)} optimal alignments ({totals}).")


if __name__ == "__main__":
    main()
