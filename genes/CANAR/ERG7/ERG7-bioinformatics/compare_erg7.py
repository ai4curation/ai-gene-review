"""Reproduce the Erg7 sequence comparisons and PANTHER graft from local inputs."""

import argparse
from pathlib import Path

from Bio import Align, SwissProt
from Bio.Align import substitution_matrices

from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--panther-db", type=Path, default=DEFAULT_DB)
    args = parser.parse_args()

    genes = Path(__file__).resolve().parents[3]
    records = []
    for organism in ("CANAR", "CANAL", "yeast"):
        with (genes / organism / "ERG7" / "ERG7-uniprot.txt").open() as handle:
            record = SwissProt.read(handle)
        records.append(record)
        print(record.accessions[0], len(record.sequence), "residues")

    aligner = Align.PairwiseAligner(
        mode="global",
        substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10,
        extend_gap_score=-0.5,
    )
    target, *donors = records
    for donor in donors:
        alignment = aligner.align(target.sequence, donor.sequence)[0]
        counts = alignment.counts()
        paired = counts.identities + counts.mismatches
        print(target.accessions[0], donor.accessions[0],
              f"{counts.identities} identities across {paired} paired residues")

    release = PantherRelease(args.panther_db)
    if release.manifest()["release"] != "19.0":
        raise ValueError("The reported graft uses PANTHER release 19.0")
    tree = release.tree("PTHR11764")
    if tree is None:
        raise ValueError("The supplied release index lacks PTHR11764")
    graft = tree.an_of["PTN001288336"]
    for an in tree.lineage(graft):
        node = tree.nodes[an]
        print(an, tree.ptn_of[an], node.taxon, node.event)
    print("leaves")
    for an in tree.leaves_below(graft):
        print(tree.ptn_of[an], tree.nodes[an].long_id)


if __name__ == "__main__":
    main()
