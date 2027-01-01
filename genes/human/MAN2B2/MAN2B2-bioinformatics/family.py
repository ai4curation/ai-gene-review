"""Measure conserved GH38 positions and PAINT clade membership in PANTHER 19.0."""
from collections import Counter
import csv
from functools import reduce
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR11607"
PAINT_NODES = ("PTN007518030", "PTN004275991", "PTN000176398", "PTN000176486")
ANCHOR = "Q9Y2E5"
POSITIONS = (36, 38, 151, 420)


def counts(items):
    return ", ".join(f"{key}={value}" for key, value in sorted(Counter(items).items()))


def measurements():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    leaves = sorted(tree.leaves_below(tree.root))
    if set(leaves) != set(alignment):
        raise ValueError("Tree and alignment cover different members.")
    by_accession = {tree.leaf(leaf).accession: leaf for leaf in leaves}

    def columns(accession, positions):
        leaf = by_accession[accession]
        index = embed_row(alignment[leaf], sequences[tree.nodes[leaf].long_id])
        result = [column_of_position(index, pos) for pos in positions]
        if None in result:
            raise ValueError(f"{accession} has an unmapped site.")
        return result

    cols = columns(ANCHOR, POSITIONS)
    signatures = {leaf: "".join(alignment[leaf][c] for c in cols) for leaf in leaves}
    if signatures[by_accession[ANCHOR]] != "HDDH":
        raise ValueError("Unexpected residues in the MAN2B2 reference.")
    yield "anchor", ANCHOR, "H36/D38/D151/H420 | one-based alignment columns " + "/".join(str(c + 1) for c in cols)
    if columns("Q29451", [197]) != [cols[2]]:
        raise ValueError("Bovine Asp197 and human Asp151 do not align.")
    yield "homology", "Q29451", "Bovine lysosomal MAN2B1 Asp197 aligns to human MAN2B2 Asp151."
    groups = {ptn: set(tree.leaves_below(tree.an_of[ptn])) for ptn in PAINT_NODES}
    for ptn, group in groups.items():
        yield "clade", ptn, f"{len(group)} leaves | " + counts(tree.subfamily_of[n] for n in group)
    for sf in sorted({tree.subfamily_of[n] for n in leaves}):
        group = [n for n in leaves if tree.subfamily_of[n] == sf]
        ancestor = reduce(tree.mrca, group)
        yield "subfamily", sf, (
            f"{len(group)} members | MRCA {tree.ptn_of[ancestor]} ({len(tree.leaves_below(ancestor))} leaves) | "
            f"under Golgi gain {sum(n in groups['PTN000176398'] for n in group)} | "
            f"under lysosome gain {sum(n in groups['PTN000176486'] for n in group)} | "
            f"H36/D38/D151/H420 columns: {counts(signatures[n] for n in group)}"
        )
    yield "site", "D151", counts(signatures[n][2] for n in leaves)
    for leaf in leaves:
        member = tree.leaf(leaf)
        scope = [p for p in PAINT_NODES if leaf in groups[p]]
        yield "member", member.accession, " | ".join((
            member.organism, tree.ptn_of[leaf], tree.subfamily_of[leaf], signatures[leaf], ",".join(scope),
        ))


if __name__ == "__main__":
    with Path(__file__).with_name("family.tsv").open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("kind", "identifier", "observation"))
        writer.writerows(measurements())
