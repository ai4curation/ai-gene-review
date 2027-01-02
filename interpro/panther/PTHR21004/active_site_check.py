"""Map human TYSND1 catalytic sites and immediate parent nodes across PTHR21004.

From the repository root, run `just fetch-panther-release` once, then
`uv run python interpro/panther/PTHR21004/active_site_check.py`.
"""

from pathlib import Path

import yaml

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


FAMILY = "PTHR21004"
ANCHOR = "Q2T9J0"
SITES = {"H372": 372, "D408": 408, "S481": 481}
OUTPUT = Path(__file__).with_name(f"{FAMILY}-active-site.yaml")


def main() -> None:
    release = PantherRelease()
    manifest = release.manifest()
    if manifest["release"] != "19.0":
        raise ValueError("This report uses PANTHER release 19.0.")
    tree = release.tree(FAMILY)
    if tree is None:
        raise ValueError(f"Missing tree for {FAMILY}")
    alignment = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    anchor = tree.find_leaf(f"UniProtKB:{ANCHOR}")
    if anchor is None:
        raise ValueError(f"Missing anchor {ANCHOR}")
    anchor_row = alignment[anchor]
    embedding = embed_row(anchor_row, sequences[tree.nodes[anchor].long_id])
    if embedding is None:
        raise ValueError("Cannot map the human alignment row to its release sequence")
    columns = {}
    for site, position in SITES.items():
        column = column_of_position(embedding, position)
        if column is None or not embedding[column][1] or anchor_row[column] != site[0]:
            raise ValueError(f"Cannot resolve human {site} to an alignment column")
        columns[site] = column

    leaves = {node for node in tree.nodes if tree.is_leaf(node)}
    if leaves != set(alignment):
        raise ValueError("Tree and alignment have different leaf sets")
    metadata = {
        "family": FAMILY,
        "release": manifest["release"],
        "tree_and_alignment": manifest["source"],
        "source_last_modified": manifest["source_last_modified"],
        "sequences": manifest["sequence_source"],
        "sequence_source_last_modified": manifest["sequence_source_last_modified"],
        "anchor": ANCHOR,
        "alignment_columns_one_based": {site: col + 1 for site, col in columns.items()},
    }
    lines = [yaml.safe_dump(metadata, sort_keys=False).rstrip(), "leaves:"]
    for node in sorted(leaves, key=lambda an: tree.leaf(an).accession):
        leaf = tree.nodes[node]
        parent = leaf.parent
        if parent is None:
            raise ValueError(f"Missing parent for {leaf.long_id}")
        row = alignment[node]
        sequence = sequences[leaf.long_id]
        embedding = embed_row(row, sequence)
        result = {
            "node": tree.ptn_of[node],
            "parent": tree.ptn_of[parent],
            "parent_event": tree.nodes[parent].event,
        }
        for site, column in columns.items():
            residue = row[column]
            if residue == "-":
                label = "gap"
            elif embedding is None or not embedding[column][1]:
                label = residue + "?"
            else:
                label = f"{residue}{embedding[column][0]}"
            result[site] = label
        result["C_terminus"] = sequence[-3:]
        # One YAML mapping per line lets reviews cite each leaf and its parent together.
        record = {tree.leaf(node).accession: result}
        lines.append("  " + yaml.safe_dump(record, default_flow_style=None, sort_keys=False,
                                           width=240).strip())
    OUTPUT.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
