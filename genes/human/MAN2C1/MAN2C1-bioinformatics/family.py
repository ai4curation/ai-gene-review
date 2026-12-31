"""Map the human catalytic-site positions onto the PANTHER 19.0 MAN2C1 tree."""
import csv
from collections import Counter
from functools import reduce
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


FAMILY = "PTHR46017"
ANCHOR = "Q9NTJ4"
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
POSITIONS = (260, 262, 372, 577)


def counts(items):
    return ", ".join(f"{key}={count}" for key, count in sorted(Counter(items).items()))


def observations():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    leaves = sorted(tree.leaves_below(tree.root))
    if set(leaves) != set(alignment):
        raise ValueError("Tree and alignment differ in membership")
    anchor, = (n for n in leaves if tree.leaf(n).accession == ANCHOR)
    sequence = sequences[tree.nodes[anchor].long_id]
    uniprot = (HERE.parent / "MAN2C1-uniprot.txt").read_text().split("\nSQ   ", 1)[1]
    canonical = "".join("".join(uniprot.splitlines()[1:]).split()).removesuffix("//")
    if canonical != sequence:
        raise ValueError("Confirm human release and UniProt numbering")
    embedding = embed_row(alignment[anchor], sequence)
    columns = [column_of_position(embedding, pos) for pos in POSITIONS]
    if None in columns:
        raise ValueError("Anchor feature outside alignment")
    for pos, col in zip(POSITIONS, columns):
        yield "anchor", f"{ANCHOR}:{pos}", f"{sequence[pos-1]} | alignment column {col+1}"

    def signature(n):
        return "".join(alignment[n][col] for col in columns)

    def group_data(group):
        ancestor = reduce(tree.mrca, sorted(group))
        return " | ".join([
            f"{len(group)} members", f"MRCA {tree.ptn_of[ancestor]} ({len(tree.leaves_below(ancestor))} leaves)",
            counts(tree.subfamily_of[n] for n in group), "aligned residues: " + counts(signature(n) for n in group),
        ])

    paint = REPO / "interpro/panther" / FAMILY / f"{FAMILY}-paint.tsv"
    with paint.open() as stream:
        nodes = {r["node"] for r in csv.DictReader(stream, delimiter="\t")}
    for node in sorted(nodes | {tree.ptn_of[n] for n in tree.nodes[tree.root].children}):
        yield "clade", node, group_data(tree.leaves_below(tree.an_of[node]))
    for sf in sorted({tree.subfamily_of[n] for n in leaves}):
        yield "subfamily", sf, group_data([n for n in leaves if tree.subfamily_of[n] == sf])
    for n in leaves:
        leaf = tree.leaf(n)
        yield "member", leaf.accession, " | ".join([
            leaf.organism, leaf.gene_id, tree.ptn_of[n], tree.subfamily_of[n], signature(n),
            f"{len(sequences[tree.nodes[n].long_id])} aa",
        ])


if __name__ == "__main__":
    with (HERE / "family.tsv").open("w", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(("kind", "identifier", "observation"))
        writer.writerows(observations())
