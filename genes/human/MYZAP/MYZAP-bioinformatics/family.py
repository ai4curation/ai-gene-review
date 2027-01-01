"""Check PTHR23171 clades and locate the measured DYNLL1-binding peptide.

Run from the repository root with the PANTHER 19.0 release database installed.
Pass the release-matched IBD.gaf to regenerate the family PAINT slice as well.
"""

import argparse
import csv
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.gene_phylo import FamilyAlignment, column_of_position
from ai_gene_review.etl.panther_paint import parse_ibd_gaf, write_family_paint
from ai_gene_review.etl.panther_release import PantherRelease

HERE = Path(__file__).resolve().parent
FAMILY = "PTHR23171"
PEPTIDE = "REIGVGCDL"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ibd-gaf", type=Path)
    args = parser.parse_args()
    release = PantherRelease()
    tree = release.tree(FAMILY)
    human = tree.find_leaf("UniProtKB:P0CAP1")
    polr2m = tree.find_leaf("UniProtKB:P0CAP2")
    alignment = FamilyAlignment(tree, release.alignment(FAMILY), release.sequences(FAMILY))
    embedding = alignment.embedding(polr2m)
    # Primary human Gdown1 deletion binding assay and crosslinks (PMID:30190596).
    regions = []
    for first, last in [(227, 298), (315, 340)]:
        columns = (column_of_position(embedding, pos) for pos in range(first, last + 1))
        regions.append([col for col in columns if col is not None and embedding[col][1]])
    with (HERE / "family.tsv").open("w") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(("accession", "organism", "leaf", "subfamily",
                         "sequence_length", "exact_peptide_start", "mrca_with_MYZAP",
                         "mrca_with_POLR2M", "region_I_mapped", "region_I_occupied",
                         "region_II_mapped", "region_II_occupied"))
        for key, sequence in sorted(release.sequences(FAMILY).items()):
            accession = key.rsplit("UniProtKB=", 1)[1]
            leaf = tree.find_leaf("UniProtKB:" + accession)
            start = sequence.find(PEPTIDE)
            counts = []
            for region in regions:
                counts.extend([len(region), sum(alignment.rows[leaf][col] not in "-." for col in region)])
            writer.writerow((accession, tree.leaf(leaf).organism, tree.ptn_of[leaf],
                             tree.subfamily_of[leaf], len(sequence),
                             start + 1 if start >= 0 else "", tree.ptn_of[tree.mrca(human, leaf)],
                             tree.ptn_of[tree.mrca(polr2m, leaf)], *counts))
    with (HERE / "clades.tsv").open("w") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(("node", "leaves", "subfamily", "subfamily_leaves"))
        for an, node in sorted(tree.ptn_of.items(), key=lambda pair: pair[1]):
            if tree.is_leaf(an):
                continue
            leaves = tree.leaves_below(an)
            composition = Counter(tree.subfamily_of[leaf] for leaf in leaves)
            for subfamily, count in sorted(composition.items()):
                writer.writerow((node, len(leaves), subfamily, count))
    if args.ibd_gaf:
        directory = Path("interpro/panther") / FAMILY
        with args.ibd_gaf.open() as source:
            write_family_paint(FAMILY, set(tree.ptn_of.values()), parse_ibd_gaf(source), directory)


if __name__ == "__main__":
    main()
