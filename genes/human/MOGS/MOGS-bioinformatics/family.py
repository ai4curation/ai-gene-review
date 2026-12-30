"""Inspect the MOGS active-site columns and PAINT placements in PANTHER 19.0."""
from collections import Counter
import csv
from functools import reduce
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR10412"
SITES = ((583, "D"), (807, "E"))


def frequencies(values):
    return ", ".join(f"{value}={count}" for value, count in sorted(Counter(values).items()))


def measurements():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    leaves = sorted(tree.leaves_below(tree.root))
    if set(alignment) != set(leaves):
        raise ValueError("Tree and alignment have different leaf sets.")
    anchor, = (leaf for leaf in leaves if tree.leaf(leaf).accession == "Q13724")
    index = embed_row(alignment[anchor], sequences[tree.nodes[anchor].long_id])
    cols = []
    for pos, aa in SITES:
        col = column_of_position(index, pos)
        if col is None or alignment[anchor][col] != aa:
            raise ValueError(f"Cannot identify human {aa}{pos}.")
        cols.append(col)
    pairs = {leaf: "".join(alignment[leaf][c] for c in cols) for leaf in leaves}
    yield "columns", "Q13724", f"D583 at column {cols[0] + 1}; E807 at column {cols[1] + 1} (one-based)."
    yeast, = (leaf for leaf in leaves if tree.leaf(leaf).accession == "P53008")
    yeast_index = embed_row(alignment[yeast], sequences[tree.nodes[yeast].long_id])
    yeast_columns = [column_of_position(yeast_index, pos) for pos in (601, 804)]
    if yeast_columns != cols or pairs[yeast] != "DE":
        raise ValueError("The yeast active-site positions differ from the human columns.")
    yield "ortholog", "P53008", "Yeast D601 and E804 align to human D583 and E807, respectively."
    for subfamily in sorted({tree.subfamily_of[leaf] for leaf in leaves}):
        group = [leaf for leaf in leaves if tree.subfamily_of[leaf] == subfamily]
        yield "subfamily", subfamily, f"{len(group)} sequences | D583/E807 columns: {frequencies(pairs[leaf] for leaf in group)}"
        common_ancestor = reduce(tree.mrca, group)
        descendants = tree.leaves_below(common_ancestor)
        yield (
            "subfamily_ancestor", subfamily,
            f"{tree.ptn_of[common_ancestor]} | {len(group)} subfamily members among {len(descendants)} descendant leaves",
        )
    for ptn in (tree.ptn_of[tree.root], "PTN000045704", "PTN008499339", "PTN007440062", "PTN000045757"):
        group = tree.leaves_below(tree.an_of[ptn])
        yield "clade", ptn, f"{len(group)} leaf sequences | {frequencies(tree.subfamily_of[leaf] for leaf in group)}"
    for leaf in leaves:
        identity = tree.leaf(leaf)
        length = len(sequences[tree.nodes[leaf].long_id])
        yield "member", identity.accession, " | ".join((identity.organism, tree.ptn_of[leaf],
                tree.subfamily_of[leaf], f"{length} aa", pairs[leaf]))
    proteins = {tree.leaf(leaf).accession: sequences[tree.nodes[leaf].long_id] for leaf in leaves}
    mg = (proteins["D8QTR2"], proteins["D8T3S4"])
    if len(mg[0]) != len(mg[1]):
        raise ValueError("The two Selaginella proteins differ in length. A direct position comparison is invalid.")
    matches = sum(a == b for a, b in zip(*mg, strict=True))
    yield "pair", "D8QTR2 / D8T3S4", f"{matches} identical positions of {len(mg[0])} in the two full-length release sequences."


if __name__ == "__main__":
    with Path(__file__).with_name("family.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("kind", "identifier", "observation"))
        writer.writerows(measurements())
