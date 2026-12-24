"""Map the human LTV1 contact region into the PANTHER 19.0 family alignment."""

import argparse
from collections import Counter
from pathlib import Path

import yaml
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


FAMILY = "PTHR21531"
HUMAN = "Q96GA3"


def measure(db):
    manifest = db.manifest()
    if manifest["release"] != "19.0":
        raise ValueError(f"Expected PANTHER 19.0, found {manifest['release']}")
    tree = db.tree(FAMILY)
    alignment = db.alignment(FAMILY)
    sequences = {name.rsplit("UniProtKB=", 1)[-1]: seq for name, seq in db.sequences(FAMILY).items()}
    leaves = tree.leaves_below(tree.root)
    human, = [leaf for leaf in leaves if tree.leaf(leaf).accession == HUMAN]
    mapping = embed_row(alignment[human], sequences[HUMAN])
    if mapping is None:
        raise ValueError("Human alignment row does not match the full-length sequence")
    site = column_of_position(mapping, 420)
    if site is None or alignment[human][site] != "K":
        raise ValueError("Human Lys420 cannot be mapped")
    columns = [col for pos in range(427, 469) if (col := column_of_position(mapping, pos)) is not None]
    rows = []
    for leaf in leaves:
        member = tree.leaf(leaf)
        segment = alignment[leaf]
        rows.append({"accession": member.accession, "organism": member.organism,
                     "subfamily": tree.subfamily_of[leaf], "length": len(sequences[member.accession]),
                     "k420_column_residue": segment[site],
                     "occupied_helix_columns": sum(segment[col] not in ".-" for col in columns)})
    groups = []
    for subfamily in sorted({row["subfamily"] for row in rows}):
        members = [row for row in rows if row["subfamily"] == subfamily]
        residues = Counter(row["k420_column_residue"] for row in members)
        groups.append({"subfamily": subfamily, "leaves": len(members),
                       "at_least_30_occupied": sum(row["occupied_helix_columns"] >= 30 for row in members),
                       "zero_occupied": sum(row["occupied_helix_columns"] == 0 for row in members),
                       "k420_column_counts": dict(sorted(residues.items()))})
    return {"release": manifest["release"], "tree_msa_source": manifest["source"],
            "full_sequence_source": manifest["sequence_source"], "family": FAMILY, "human": HUMAN,
            "k420_column": site + 1, "helix_columns": [col + 1 for col in columns], "subfamilies": groups,
            "members": sorted(rows, key=lambda row: row["accession"])}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(yaml.safe_dump(measure(PantherRelease(args.database)), sort_keys=False))
