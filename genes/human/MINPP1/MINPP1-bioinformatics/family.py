"""Summarize the MINPP1 branches and the human catalytic histidine in PANTHER 19.0."""
import csv
import re
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR20963"
HERE = Path(__file__).resolve().parent
PAINT = Path("interpro/panther") / FAMILY / f"{FAMILY}-paint.tsv"


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    human = tree.find_leaf("UniProtKB:Q9UNW1")
    sequence = sequences[tree.nodes[human].long_id]
    embedding = embed_row(alignment[human], sequence)
    column = column_of_position(embedding, 89)
    if column is None or alignment[human][column] != "H":
        raise ValueError("Human MINPP1 His89 could not be mapped uniquely")

    with PAINT.open() as stream:
        gains = {row["node"] for row in csv.DictReader(stream, delimiter="\t")}
    nodes = [tree.root, *(tree.an_of[ptn] for ptn in sorted(gains))]
    with (HERE / "family.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["group", "id", "observations"])
        for node in nodes:
            leaves = tree.leaves_below(node)
            subfamilies = Counter(tree.subfamily_of[leaf].split(":")[-1] for leaf in leaves)
            contents = ", ".join(f"{sf}={n}" for sf, n in sorted(subfamilies.items()))
            writer.writerow(["node", tree.ptn_of[node], f"{len(leaves)} leaves | {contents}"])
        for leaf in tree.leaves_below(tree.root):
            row = alignment.get(leaf)
            if row:
                residue = row[column]
            else:
                residue = "unaligned"
            member = tree.leaf(leaf)
            ancestor_ids = {tree.ptn_of[node] for node in tree.lineage(leaf)}
            groups = ",".join(sorted(ancestor_ids & gains)) or "none"
            full_sequence = sequences[tree.nodes[leaf].long_id]
            histidines = [str(match.start() + 2) for match in re.finditer(r"RHG.R.P", full_sequence)]
            features = [
                member.organism,
                tree.subfamily_of[leaf],
                f"aligned to Q9UNW1 H89: {residue}",
                "full-sequence RHGxRxP histidines: " + (",".join(histidines) or "none"),
                f"gain nodes: {groups}",
            ]
            writer.writerow(["member", member.accession, " | ".join(features)])


if __name__ == "__main__":
    main()
