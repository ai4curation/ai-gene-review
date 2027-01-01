"""Print the PANTHER 19.0 EF-hand columns and C-terminal domain coverage for EFCAB12."""
import re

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
    # Anchor the register by locating the PS00018 pattern in the ungapped dog window.
    dog = next(node for node in leaves if tree.leaf(node).accession == "A0A8I3PXS3")
    assert domain[24] - domain[13] == 11
    dog_window = "".join(alignment[dog][i].upper() for i in domain)
    assert "-" not in dog_window
    pattern = r"D[^W][DNS][^ILVFYW][DENSTG][DNQGHRK][^GP][LIVMC][DENQSTAGC]..[DE][LIVMFYW]"
    starts = [m.start() for m in re.finditer(pattern, dog_window)]
    assert starts == [13]
    loop_start, = starts
    for node in leaves:
        member = tree.leaf(node)
        segment = "".join(alignment[node][i].upper() for i in domain)
        sequence = alignment[node].upper()
        coverage = sum(sequence[i] != "-" for i in c_terminal)
        identities = sum(sequence[i] == row[i] for i in c_terminal)
        loop = segment[loop_start:loop_start + 12]
        print(member.organism, member.accession, tree.ptn_of[node], segment, loop[3],
              loop[0], loop[2], loop[4], loop[6], loop[8], loop[11], coverage, identities, sep=" | ")


if __name__ == "__main__":
    main()
