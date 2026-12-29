"""Compare KT2440 ZnuA/B with E. coli K-12 subunits and inspect the znuB TreeGrafter node."""

import argparse
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease


def compare(release, symbol, family, accession):
    gene_dir = Path(__file__).resolve().parents[2] / symbol
    query = str(SeqIO.read(gene_dir / f"{symbol}-uniprot.txt", "swiss").seq)
    subject, = (
        seq for label, seq in release.sequences(family).items()
        if label.split("|")[-1] == f"UniProtKB={accession}"
    )
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(query, subject)[0]
    paired = [(q, s) for q, s in zip(*alignment.indices) if q >= 0 and s >= 0]
    identical = sum(query[q] == subject[s] for q, s in paired)
    print(f"{symbol} vs {accession}: {identical}/{len(paired)} paired residues identical; "
          f"{len(paired)}/{len(query)} target residues aligned to residues of the homolog.")
    if symbol == "PP_0120":
        positions = {s + 1: q + 1 for q, s in paired}
        for pos in (59, 60, 143, 207):
            mapped = positions[pos]
            print(f"E. coli {subject[pos - 1]}{pos} -> KT2440 {query[mapped - 1]}{mapped}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", nargs="?", type=Path, default=DEFAULT_DB)
    release = PantherRelease(parser.parse_args().database)
    if release.manifest()["release"] != "19.0":
        raise ValueError("Expected PANTHER release 19.0")
    compare(release, "PP_0120", "PTHR42953", "P39172")
    compare(release, "znuB", "PTHR30477", "P39832")
    tree = release.tree("PTHR30477")
    graft = tree.an_of["PTN002412001"]
    print("Leaves below PTN002412001:")
    for node in tree.leaves_below(graft):
        leaf = tree.leaf(node)
        print(leaf.organism, leaf.gene_id, leaf.accession)


if __name__ == "__main__":
    main()
