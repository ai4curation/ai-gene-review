"""Print PANTHER 19.0 alignment columns corresponding to the human EF-hand."""
from pathlib import Path

from Bio import SwissProt

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    tree = release.tree("PTHR46788")
    alignment = release.alignment("PTHR46788")
    leaves = tree.leaves_below(tree.root)
    human = next(node for node in leaves if tree.leaf(node).accession == "A4FU69")
    with Path("genes/human/EFCAB5/EFCAB5-uniprot.txt").open() as handle:
        canonical = SwissProt.read(handle).sequence
    domain = canonical[868:904]
    aligned = alignment[human].upper()
    release_sequence = aligned.replace("-", "")
    assert release_sequence.count(domain) == 1
    offset = release_sequence.index(domain)
    ungapped_columns = [i for i, aa in enumerate(aligned) if aa != "-"]
    columns = ungapped_columns[offset:offset + len(domain)]
    for node in leaves:
        member = tree.leaf(node)
        segment = "".join(alignment[node][i].upper() for i in columns)
        contact_columns = "".join(segment[pos - 869] for pos in (882, 884, 886, 893))
        print(member.organism, member.accession, tree.ptn_of[node], segment, contact_columns, sep=" | ")


if __name__ == "__main__":
    main()
