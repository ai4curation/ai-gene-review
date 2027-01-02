"""Compare an aligned reference ligand with all optimal pairwise local placements."""

import argparse
from Bio import Align, AlignIO
from Bio.Align import substitution_matrices


def site_label(sequence, index):
    if index < 0:
        return "gap"
    return f"{sequence[index]}{index + 1}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("alignment")
    parser.add_argument("anchor", help="Reference FASTA identifier")
    parser.add_argument("target", help="Target FASTA identifier")
    parser.add_argument("positions", type=int, nargs="+", help="One-based reference positions")
    args = parser.parse_args()
    rows = {record.id: str(record.seq) for record in AlignIO.read(args.alignment, "fasta")}
    anchor_row, target_row = rows[args.anchor], rows[args.target]
    anchor, target = anchor_row.replace("-", ""), target_row.replace("-", "")
    columns = [column for column, residue in enumerate(anchor_row) if residue != "-"]
    aligner = Align.PairwiseAligner(mode="local", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                    open_gap_score=-10, extend_gap_score=-0.5)
    pairwise = aligner.align(anchor, target)
    placements = {position: set() for position in args.positions}
    for position in placements:
        if not 1 <= position <= len(anchor):
            parser.error(f"{position} is outside {args.anchor}")
    for alignment in pairwise:
        indices = alignment.indices
        inverse = alignment.inverse_indices[0]
        for position, labels in placements.items():
            column = inverse[position - 1]
            labels.add("unaligned" if column < 0 else site_label(target, indices[1, column]))
    print(f"Anchor {args.anchor}, target {args.target}, {len(pairwise)} optimal local alignments")
    print("| Anchor | Multiple alignment | Pairwise placements |")
    print("|---|---|---|")
    for position, labels in placements.items():
        column = columns[position - 1]
        index = len(target_row[:column + 1].replace("-", "")) - 1
        msa_label = "gap" if target_row[column] == "-" else site_label(target, index)
        print(f"| {site_label(anchor, position - 1)} | {msa_label} | {', '.join(sorted(labels))} |")


if __name__ == "__main__":
    main()
