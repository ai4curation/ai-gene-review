"""Map the human death domain into the PANTHER 19.0 EDARADD alignment."""
from pathlib import Path

from Bio import SwissProt

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    tree = release.tree("PTHR28469")
    alignment = release.alignment("PTHR28469")
    leaves = tree.leaves_below(tree.root)
    human = next(node for node in leaves if tree.leaf(node).organism == "HUMAN")
    with Path("genes/human/EDARADD/EDARADD-uniprot.txt").open() as record:
        domain = SwissProt.read(record).sequence[122:202]
    anchor = alignment[human].upper()
    sequence = anchor.replace("-", "")
    assert sequence.count(domain) == 1
    offset = sequence.index(domain)
    columns = [column for column, aa in enumerate(anchor) if aa != "-"][offset:offset + len(domain)]
    for node in leaves:
        member = tree.leaf(node)
        segment = "".join(alignment[node][col].upper() for col in columns)
        matches = sum(a == b for a, b in zip(segment, domain))
        print(member.organism, member.accession, tree.ptn_of[node], tree.subfamily_of[node],
              f"{matches}/{len(domain)}", segment, sep=" | ")


if __name__ == "__main__":
    main()
