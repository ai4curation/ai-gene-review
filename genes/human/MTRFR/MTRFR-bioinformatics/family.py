"""Map the GGQ loop and localization gain in the PANTHER 19.0 family alignment."""
import argparse
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def summarize(database):
    release = PantherRelease(database)
    family = "PTHR46203"
    tree = release.tree(family)
    leaves = tree.leaves_below(tree.root)
    nodes = {ptn: node for node, ptn in tree.ptn_of.items()}
    alignment = release.alignment(family)
    human = next(n for n in leaves if tree.leaf(n).accession == "Q9H3J6")
    sequence = next(s for key, s in release.sequences(family).items() if key.endswith("UniProtKB=Q9H3J6"))
    embedded = embed_row(alignment[human], sequence)
    for position in (71, 72, 73):
        col = column_of_position(embedded, position)
        if col is None or alignment[human][col] != sequence[position - 1]:
            raise ValueError(f"Cannot map Q9H3J6 residue {position}")
        residue = sequence[position - 1]
        count = sum(alignment[n][col] == residue for n in leaves)
        print(f"Q9H3J6 {residue}{position}: {count}/{len(leaves)} identical at alignment column {col+1}.")
    for ptn in ("PTN000117736", "PTN000117737", "PTN008194267"):
        members = tree.leaves_below(nodes[ptn])
        print(f"{ptn}: {len(members)} leaves.")
        if ptn == "PTN008194267":
            print("Sister-clade accessions:", ", ".join(sorted(tree.leaf(n).accession for n in members)) + ".")
    outside = set(leaves) - set(tree.leaves_below(nodes["PTN000117736"]))
    print("Outside the gain:", ", ".join(sorted(tree.leaf(n).accession for n in outside)) + ".")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    summarize(parser.parse_args().database)
