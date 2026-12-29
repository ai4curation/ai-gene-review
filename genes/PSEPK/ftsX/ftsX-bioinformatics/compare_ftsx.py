"""Locate the KT2440 FtsX graft and compare it with experimentally studied FtsX proteins."""

import argparse
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease

FAMILY = "PTHR47755"
GRAFT = "PTN002935965"
HOMOLOGS = ("Q9I6B9", "P0AC30")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", nargs="?", type=Path, default=DEFAULT_DB)
    release = PantherRelease(parser.parse_args().database)
    if release.manifest()["release"] != "19.0":
        raise ValueError("Expected PANTHER release 19.0")

    tree = release.tree(FAMILY)
    graft = tree.an_of[GRAFT]
    for node in tree.leaves_below(graft):
        leaf = tree.leaf(node)
        print(f"{GRAFT}: {leaf.organism} {leaf.gene_id} {leaf.accession}")

    flatfile = Path(__file__).resolve().parents[1] / "ftsX-uniprot.txt"
    target = str(SeqIO.read(flatfile, "swiss").seq)
    sequences = release.sequences(FAMILY)
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    for accession in HOMOLOGS:
        subject, = (seq for label, seq in sequences.items() if label.endswith(f"|UniProtKB={accession}"))
        alignment = aligner.align(target, subject)[0]
        pairs = [(q, s) for q, s in zip(*alignment.indices) if q >= 0 and s >= 0]
        identical = sum(target[q] == subject[s] for q, s in pairs)
        print(f"{accession}: {identical}/{len(pairs)} paired residues identical; "
              f"{len(pairs)}/{len(target)} KT2440 residues paired.")


if __name__ == "__main__":
    main()
