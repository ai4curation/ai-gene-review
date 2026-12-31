"""Compare the galectin-1 sugar-binding site with LGALSL in PANTHER release 19.0."""
import csv
from collections import Counter
from functools import reduce
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


HERE = Path(__file__).resolve().parent
FAMILY = "PTHR11346"
ANCHOR = "P09382"
# Two residues shifted in the binding pocket of the galectin-1 R111H mutant
# (PMID:15476813). UniProt counts the cleaved initiator methionine.
POSITIONS = (53, 69)
TERMS = {"GO:0030246", "GO:0016936", "GO:0030395"}
EXAMPLES = {
    "P09382", "P11762", "P07583", "P17931", "O00182", "Q96DT0",
    "Q3ZCW2", "Q5ZHQ2", "Q8VED9", "Q7TPX9", "B4F7A3", "Q6NVI7",
    "Q9VPI6", "Q18625", "P36573", "Q6IQI2", "Q9Z144", "O08573",
    "A0A2G2YWN9", "B8LBZ9", "Q98UD4", "P05162",
}


def summarize(values):
    return ", ".join(f"{value}={n}" for value, n in sorted(Counter(values).items()))


def observations():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    leaves = sorted(tree.leaves_below(tree.root))
    if set(leaves) != set(alignment):
        raise ValueError("Tree and alignment membership differ")
    by_accession = {tree.leaf(node).accession: node for node in leaves}
    anchor = by_accession[ANCHOR]

    def embedding(node):
        return embed_row(alignment[node], sequences[tree.nodes[node].long_id])

    columns = [column_of_position(embedding(anchor), p) for p in POSITIONS]
    if None in columns or "".join(alignment[anchor][i] for i in columns) != "HW":
        raise ValueError("The annotated human galectin-1 positions did not map")
    for pos, col in zip(POSITIONS, columns):
        yield "anchor", f"{ANCHOR}:{pos}", f"{alignment[anchor][col]} | alignment column {col + 1}"

    def pocket(node):
        return "".join(alignment[node][i] for i in columns)

    def clade_row(key, node):
        group = tree.leaves_below(node)
        return "clade", key, " | ".join([
            f"{len(group)} leaves", summarize(tree.subfamily_of[n] for n in group),
            "pocket columns " + summarize(pocket(n) for n in group),
        ])

    paint_path = HERE.parents[3] / "interpro/panther" / FAMILY / f"{FAMILY}-paint.tsv"
    with paint_path.open() as handle:
        nodes = {r["node"] for r in csv.DictReader(handle, delimiter="\t") if r["go_id"] in TERMS}
    nodes.update(tree.ptn_of[n] for n in tree.nodes[tree.root].children)
    sf = [n for n in leaves if tree.subfamily_of[n] == FAMILY + ":SF98"]
    sf_root = reduce(tree.mrca, sf)
    yield "subfamily", FAMILY + ":SF98", f"{len(sf)} classified leaves | MRCA {tree.ptn_of[sf_root]} | {len(tree.leaves_below(sf_root))} leaves below MRCA"
    nodes.add(tree.ptn_of[sf_root])
    for node_id in sorted(nodes):
        yield clade_row(node_id, tree.an_of[node_id])

    for accession in sorted(EXAMPLES):
        node = by_accession[accession]
        leaf = tree.leaf(node)
        row = embedding(node)
        positions = []
        for col in columns:
            if row is None or not row[col][1]:
                positions.append("unresolved")
            elif row[col][0] == 0:
                positions.append("gap")
            else:
                positions.append(f"{alignment[node][col]}{row[col][0]}")
        yield "member", accession, " | ".join([
            leaf.organism, leaf.gene_id, tree.subfamily_of[node], tree.ptn_of[node],
            "galectin-1 H53/W69 equivalents " + "/".join(positions),
        ])


if __name__ == "__main__":
    with (HERE / "binding_site.tsv").open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(("kind", "identifier", "observation"))
        writer.writerows(observations())
