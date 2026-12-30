"""Compare the human isoform-variable segment with the PANTHER 19.0 family."""
from Bio import SwissProt

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    tree = release.tree("PTHR32003")
    alignment = release.alignment("PTHR32003")
    leaves = tree.leaves_below(tree.root)
    node = next(n for n in leaves if tree.leaf(n).accession == "Q6PEV8")
    human = alignment[node].upper()
    with open("genes/human/FAM199X/FAM199X-uniprot.txt") as handle:
        canonical = SwissProt.read(handle).sequence

    # These are canonical positions present in the released human alignment row.
    spans = [(1, 25), (31, 264), (282, 296), (310, 388)]
    positions = [p for start, end in spans for p in range(start, end + 1)]
    assert "".join(canonical[p - 1] for p in positions) == human.replace("-", "")
    columns = [i for i, residue in enumerate(human) if residue != "-"]
    deleted, retained = [], []
    for pos, col in zip(positions, columns, strict=True):
        (deleted if 290 <= pos <= 332 else retained).append(col)

    subfamilies = {tree.subfamily_of[leaf] for leaf in leaves}
    print("Root:", tree.ptn_of[tree.root], "Leaves:", len(leaves), "Subfamilies:", ", ".join(sorted(subfamilies)))
    print("Region columns:", len(deleted), "Other columns:", len(retained))
    for leaf_node in leaves:
        target = alignment[leaf_node].upper()
        leaf = tree.leaf(leaf_node)
        print(leaf.organism, leaf.accession, tree.ptn_of[leaf_node],
              sum(target[i] != "-" for i in deleted),
              sum(target[i] == human[i] for i in deleted),
              sum(target[i] == human[i] for i in retained), sep=" | ")


if __name__ == "__main__":
    main()
