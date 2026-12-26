"""Report the pinned PANTHER 19.0 placement and alignment of mS25/mL61 homologs."""
from collections import Counter

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def main():
    family = "PTHR13274"
    release = PantherRelease()
    tree = release.tree(family)
    msa = release.alignment(family)
    leaves = {tree.leaf(node).accession: node for node in tree.leaves_below(tree.root)}
    sequences = {key.split("UniProtKB=")[-1]: seq for key, seq in release.sequences(family).items()}
    human = msa[leaves["P82663"]]
    embedded = embed_row(human, sequences["P82663"])
    positions = (72, 139, 141, 149, 162)
    columns = [column_of_position(embedded, pos) for pos in positions]
    print("Human positions " + ", ".join(map(str, positions)) + " correspond to alignment columns " +
          ", ".join(str(c + 1) for c in columns) + ".")
    motif_counts = Counter()
    for acc, node in sorted(leaves.items()):
        row = msa[node]
        residues = "".join(row[c] for c in columns)
        motif_counts[residues[1:4]] += 1
        print(f"{acc} {tree.leaf(node).organism} {tree.ptn_of[node]} {tree.subfamily_of[node]} residues {residues}.")
    paired = [(a,b) for a,b in zip(human, msa[leaves["P82669"]]) if a.isalpha() and b.isalpha()]
    print(f"Bovine P82669 and human P82663 share {sum(a == b for a,b in paired)}/{len(paired)} jointly occupied columns.")
    print(f"PANTHER 19.0: {motif_counts['CCC']}/{len(leaves)} reference leaves retain all three aligned cysteines.")


if __name__ == "__main__":
    main()
