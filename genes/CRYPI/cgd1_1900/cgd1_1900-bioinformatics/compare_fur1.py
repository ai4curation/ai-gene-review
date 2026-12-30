"""Compare natural UPRT homologs and project the fission yeast binding features."""
from pathlib import Path

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices

HERE = Path(__file__).resolve().parent
GENES = HERE.parents[2]


def mapped_positions(alignments, positions):
    """Collect all distinct target positions across equally scoring local alignments."""
    mapped = {position: set() for position in positions}
    for alignment in alignments:
        source, target = alignment.indices
        pairs = {i + 1: j for i, j in zip(source, target) if i >= 0}
        for position in positions:
            j = pairs.get(position, -1)
            mapped[position].add("gap" if j < 0 else f"{alignment.query[j]}{j + 1}")
    return mapped


def main():
    standalone = SeqIO.read(HERE.parent / "cgd1_1900-uniprot.txt", "swiss")
    budding = SeqIO.read(GENES / "yeast/FUR1/FUR1-uniprot.txt", "swiss")
    anchor = SeqIO.read(GENES / "SCHPO/SPAC1B3.01c/SPAC1B3.01c-uniprot.txt", "swiss")
    fusion = SeqIO.read(HERE / "Q5CVT8.fasta", "fasta")
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    indices = aligner.align(standalone.seq, budding.seq)[0].indices
    pairs = [(i, j) for i, j in zip(*indices) if i >= 0 and j >= 0]
    identical = sum(standalone.seq[i] == budding.seq[j] for i, j in pairs)
    print(f"{identical} identical / {len(pairs)} paired residues. Unpaired residues: "
          f"{len(standalone) - len(pairs)} in Q5CSN9, {len(budding) - len(pairs)} in P18562.")

    features = [f for f in anchor.features if f.type == "BINDING" and f.qualifiers["ligand"] != "GTP"]
    positions = sorted({i + 1 for feature in features for i in feature.location})
    aligner.mode = "local"
    targets = [budding, standalone, fusion]
    calls = [mapped_positions(aligner.align(anchor.seq, record.seq), positions) for record in targets]
    print("O13867 | P18562 | Q5CSN9 | Q5CVT8 | fission yeast feature")
    for position in positions:
        ligands = sorted({f.qualifiers["ligand"] for f in features if position - 1 in f.location})
        row = [f"{anchor.seq[position - 1]}{position}"]
        row += ["/".join(sorted(call[position])) for call in calls]
        print(" | ".join([*row, ", ".join(ligands)]))


if __name__ == "__main__":
    main()
