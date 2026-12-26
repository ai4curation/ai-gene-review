"""Map experimentally characterized yeast Get3 regions onto the Sal-1 sequence."""
from pathlib import Path

from Bio import Align, SwissProt
from Bio.Align import substitution_matrices


def sequence(path):
    with path.open() as source:
        return SwissProt.read(source).sequence


def main():
    gene = Path(__file__).resolve().parents[1]
    yeast = sequence(gene.parents[1] / "yeast/GET3/GET3-uniprot.txt")
    sal = sequence(gene / "PVX_089705-uniprot.txt")
    aligner = Align.PairwiseAligner(
        mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10, extend_gap_score=-0.5,
    )
    alignment = aligner.align(yeast, sal)[0]
    mapping = {y + 1: p + 1 for y, p in zip(*alignment.indices) if y >= 0 and p >= 0}
    print("# Residue correspondence between yeast Q12154 and Sal-1 A5K5W9\n")
    for label, start, end in [("ATP-binding loop", 26, 33), ("Catalytic site", 57, 57),
                              ("Zinc-binding segment", 285, 288)]:
        positions = [mapping[pos] for pos in range(start, end + 1)]
        first, last = positions[0], positions[-1]
        if positions != list(range(first, last + 1)):
            raise ValueError(f"Discontinuous alignment in {label}")
        print(f"{label}: yeast {start}–{end} {yeast[start-1:end]} aligns to "
              f"Sal-1 {first}–{last} {sal[first-1:last]}.")


if __name__ == "__main__":
    main()
