"""Map two human MCIDAS variant sites through the PANTHER 19.0 family alignment."""
import csv
import sys
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    family = "PTHR13372"
    tree = release.tree(family)
    alignment = release.alignment(family)
    human_leaf = tree.find_leaf("UniProtKB:D6RGH6")
    human_row = alignment[human_leaf]
    uniprot = Path(__file__).resolve().parents[1] / "MCIDAS-uniprot.txt"
    sequence = "".join(uniprot.read_text().split("\nSQ   SEQUENCE")[1].split("\n", 1)[1].split("//")[0].split())
    # The release trims insertions. Anchor each residue in a unique uninterrupted
    # local peptide found in both the canonical sequence and the trimmed row.
    ungapped = human_row.replace("-", "").replace(".", "")
    columns = [i for i, aa in enumerate(human_row) if aa not in ".-"]
    mapped = []
    for pos, expected in [(366, "G"), (381, "R")]:
        peptide = sequence[pos - 6:pos + 4]
        assert sequence[pos - 1] == expected and sequence.count(peptide) == ungapped.count(peptide) == 1, (pos, peptide)
        col = columns[ungapped.index(peptide) + 5]
        assert human_row[col] == expected
        mapped.append(col)
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["organism", "accession", "subfamily", "leaf", *[f"column_{c + 1}" for c in mapped]])
    for an in sorted(tree.leaves_below(tree.root), key=lambda a: (tree.subfamily_of[a], tree.leaf(a).organism, tree.leaf(a).accession)):
        leaf = tree.leaf(an)
        writer.writerow([leaf.organism, leaf.accession, tree.subfamily_of[an], tree.ptn_of[an], *[alignment[an][c] for c in mapped]])


if __name__ == "__main__":
    main()
