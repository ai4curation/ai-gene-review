"""Print the PANTHER 19.0 EF-hand columns and C-terminal domain coverage for EFCAB12."""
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
    ungapped = row.replace("-", "")
    assert ungapped[:231] == canonical[:231]
    domain = columns[195:231]
    # Release 19.0 omits canonical residue 444; anchor the surrounding sequence.
    anchor = canonical[349:443] + canonical[444:454]
    assert ungapped.count(anchor) == 1
    start = ungapped.index(anchor)
    c_terminal = columns[start:start + 94]
    for node in leaves:
        member = tree.leaf(node)
        segment = "".join(alignment[node][i].upper() for i in domain)
        sequence = alignment[node].upper()
        coverage = sum(sequence[i] != "-" for i in c_terminal)
        identities = sum(sequence[i] == row[i] for i in c_terminal)
        print(member.organism, member.accession, tree.ptn_of[node], segment, segment[16],
              coverage, identities, sep=" | ")


if __name__ == "__main__":
    main()
