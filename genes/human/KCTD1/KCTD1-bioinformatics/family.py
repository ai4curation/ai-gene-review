"""Summarize PTHR14499 PAINT clades and two experimentally tested KCTD1 positions."""
import csv
from collections import Counter
from functools import reduce
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR14499"
ANCHOR = "Q719H9"
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
FAMILY_DIR = ROOT / "interpro" / "panther" / FAMILY


def counts(values):
    return ", ".join(f"{value}={n}" for value, n in sorted(Counter(values).items()))


def measurements():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    leaves = sorted(tree.leaves_below(tree.root))
    if set(leaves) != set(alignment):
        raise ValueError("Release tree and alignment differ in membership.")
    anchor = next(leaf for leaf in leaves if tree.leaf(leaf).accession == ANCHOR)
    index = embed_row(alignment[anchor], sequences[tree.nodes[anchor].long_id])
    positions = (20, 69)
    columns = [column_of_position(index, pos) for pos in positions]
    # Insertions relative to the family profile can be absent even in the anchor.
    mapped = [(pos, col) for pos, col in zip(positions, columns) if col is not None]
    for pos, col in zip(positions, columns):
        result = "outside family alignment" if col is None else f"column {col+1}, {alignment[anchor][col]}"
        yield "site", f"{ANCHOR}:{pos}", result
    with (FAMILY_DIR / f"{FAMILY}-paint.tsv").open() as stream:
        nodes = sorted({row["node"] for row in csv.DictReader(stream, delimiter="\t")})
    groups = {node: set(tree.leaves_below(tree.an_of[node])) for node in nodes}
    for node, group in groups.items():
        yield "clade", node, f"{len(group)} leaves | " + counts(tree.subfamily_of[n] for n in group)
    for sf in sorted({tree.subfamily_of[n] for n in leaves}):
        group = [n for n in leaves if tree.subfamily_of[n] == sf]
        ancestor = reduce(tree.mrca, group)
        sites = [f"KCTD1 {pos}: " + counts(alignment[n][col] for n in group) for pos, col in mapped]
        yield "subfamily", sf, " | ".join([
            f"{len(group)} members", f"MRCA {tree.ptn_of[ancestor]} ({len(tree.leaves_below(ancestor))} leaves)",
            *sites,
        ])
    for leaf in leaves:
        member = tree.leaf(leaf)
        yield "member", member.accession, " | ".join([
            member.organism, tree.ptn_of[leaf], tree.subfamily_of[leaf],
            ", ".join(node for node in nodes if leaf in groups[node]) or "outside assessed gains",
        ])


if __name__ == "__main__":
    with (HERE / "family.tsv").open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("kind", "identifier", "observation"))
        writer.writerows(measurements())
