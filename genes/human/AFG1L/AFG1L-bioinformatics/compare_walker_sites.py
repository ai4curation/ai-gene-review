"""Compare the two human mutagenesis sites across PANTHER 19.0 family leaves."""
from collections import Counter
from pathlib import Path

from Bio import SeqIO

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    tree = release.tree("PTHR12169")
    alignment = release.alignment("PTHR12169")
    leaves = tree.leaves_below(tree.root)
    human = next(node for node in leaves if tree.nodes[node].long_id.endswith("=Q8WV93"))
    record = Path(__file__).resolve().parents[1] / "AFG1L-uniprot.txt"
    sequence = str(SeqIO.read(record, "swiss").seq)
    columns = []
    for position, residue in [(142, "K"), (214, "E")]:
        segment = sequence[position - 5:position + 4]
        assert segment[4] == residue and alignment[human].count(segment) == 1
        columns.append(alignment[human].index(segment) + 4)

    pairs = {node: "".join(alignment[node][column] for column in columns) for node in leaves}
    print("PANTHER 19.0 alignment columns (one-based):", *(c + 1 for c in columns))
    for subfamily in sorted({tree.subfamily_of[node] for node in leaves}):
        members = [node for node in leaves if tree.subfamily_of[node] == subfamily]
        counts = Counter(pairs[node] for node in members)
        print(subfamily, len(members), " ".join(f"{pair}={n}" for pair, n in sorted(counts.items())))

    representatives = {"Q8WV93", "P64612", "P32317", "Q8L517", "Q38AF7", "Q5TYS0", "Q95YE1", "Q9SKJ6", "Q5XET7"}
    for node in sorted(leaves, key=lambda n: tree.nodes[n].long_id):
        label = tree.nodes[node].long_id
        if label.rsplit("=", 1)[-1] in representatives or pairs[node] != "KE":
            print(label, tree.subfamily_of[node], pairs[node])


if __name__ == "__main__":
    main()
