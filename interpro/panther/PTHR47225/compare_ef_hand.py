"""Print the PANTHER 19.0 columns for the human EFCAB12 EF-hand profile."""
from Bio import SwissProt
from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    tree = release.tree("PTHR47225")
    alignment = release.alignment("PTHR47225")
    leaves = tree.leaves_below(tree.root)
    human = next(node for node in leaves if tree.leaf(node).accession == "Q6NXP0")
    row = alignment[human].upper()
    columns = [i for i, aa in enumerate(row) if aa != "-"]
    with open("genes/human/EFCAB12/EFCAB12-uniprot.txt") as handle:
        canonical = SwissProt.read(handle).sequence
    assert row.replace("-", "")[:231] == canonical[:231]
    domain = columns[195:231]
    for node in leaves:
        member = tree.leaf(node)
        segment = "".join(alignment[node][i].upper() for i in domain)
        print(member.organism, member.accession, tree.ptn_of[node], segment, segment[16], sep=" | ")


if __name__ == "__main__":
    main()
