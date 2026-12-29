"""Check the Q96EH3 sequence, His178 column and PAINT loss boundaries in PANTHER 19.0."""
import argparse
from collections import Counter
from pathlib import Path
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def summarize(db):
    release = PantherRelease(db)
    family = "PTHR21043"
    tree = release.tree(family)
    nodes = {ptn: n for n, ptn in tree.ptn_of.items()}
    leaves = set(tree.leaves_below(tree.root))
    human = next(n for n in leaves if tree.leaf(n).accession == "Q96EH3")
    seq = next(s for key, s in release.sequences(family).items() if key.endswith("UniProtKB=Q96EH3"))
    alignment = release.alignment(family)
    col = column_of_position(embed_row(alignment[human], seq), 178)
    if col is None or alignment[human][col] != "H" or seq[170:178] != "DFGSMVIH":
        raise ValueError("His178 cannot be mapped to the human Figure 6A motif")
    print(f"Q96EH3 residues 171–178: {seq[170:178]}. Residue 185: {seq[184]}.")
    counts = Counter(alignment[n][col] for n in leaves)
    print(f"His178 aligns at column {col+1}: H {counts['H']}, N {counts['N']}, gaps {counts['-']}, total {len(leaves)}.")
    for sf in sorted({tree.subfamily_of[n] for n in leaves}):
        counts = Counter(alignment[n][col] for n in leaves if tree.subfamily_of[n] == sf)
        print(f"{sf}: H {counts['H']}, N {counts['N']}, gaps {counts['-']}.")
    root, euk, bacteria, plastid = (set(tree.leaves_below(nodes[k])) for k in
                                    ("PTN000471516", "PTN000471517", "PTN000471562", "PTN004529980"))
    sf3 = {n for n in leaves if tree.subfamily_of[n] == "PTHR21043:SF3"}
    if not sf3 or not sf3.issubset(plastid):
        raise ValueError("SF3 does not fall entirely within the proposed plastid branch")
    for leaf in sorted(tree.leaf(n) for n in sf3):
        print(f"PTN004529980\tPTHR21043:SF3\t{leaf.organism}\t{leaf.accession}")
    retained = root - bacteria - plastid
    if retained != euk - plastid or human not in retained:
        raise ValueError("Root and eukaryotic gains differ after the recorded losses")
    arabidopsis, = (n for n in leaves if tree.leaf(n).accession == "Q9CAF9")
    if tree.subfamily_of[arabidopsis] != "PTHR21043:SF0" or arabidopsis not in retained:
        raise ValueError("Q9CAF9 is outside the expected retained SF0 scope")
    print(f"Q9CAF9 ({tree.leaf(arabidopsis).organism}), leaf {tree.ptn_of[arabidopsis]}, "
          f"{tree.subfamily_of[arabidopsis]}: inside PTN000471517, outside PTN004529980, "
          f"among the {len(retained)} retained leaves.")
    print(f"PTN000471516: {len(root)} leaves. PTN000471562: {len(bacteria)} leaves. PTN004529980: {len(plastid)} leaves.")
    print(f"PTN000471517: {len(euk)} leaves. Both effective mitochondrial scopes contain {len(retained)} leaves, including Q96EH3.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("database", type=Path)
    summarize(cli.parse_args().database)
