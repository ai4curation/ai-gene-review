"""Regenerate PTHR21610-walker-motifs.yaml from the release-19 alignment.

From the repository root, run
uv run python interpro/panther/PTHR21610/extract_walker_motifs.py
"""

from pathlib import Path

import yaml

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease


def main() -> None:
    family = "PTHR21610"
    release = "19.0"
    database = Path(".cache/panther_release") / f"PANTHER{release}.sqlite"
    panther = PantherRelease(database)
    tree = panther.tree(family)
    if tree is None:
        raise ValueError(f"{family} is missing from {database}")

    alignment = FamilyAlignment(tree, panther.alignment(family), panther.sequences(family))
    leaves = tree.leaves_below(tree.root)
    human = next(node for node in leaves if tree.leaf(node).accession == "A3KMH1")
    embedding = alignment.embedding(human)
    if embedding is None:
        raise ValueError("Could not map human VWA8 residues to the masked alignment")

    columns = {}
    for motif, start, end, expected in [
        ("walker_a", 447, 454, "GGKGCGKT"),
        ("walker_b", 510, 515, "LVLLDG"),
    ]:
        indices = [
            index for index, (position, _) in enumerate(embedding) if start <= position <= end
        ]
        if "".join(alignment.rows[human][i] for i in indices) != expected:
            raise ValueError(f"The human alignment does not match {expected} at {start}–{end}")
        columns[motif] = indices

    records = []
    for node in leaves:
        record = {"accession": tree.leaf(node).accession}
        for motif, indices in columns.items():
            record[motif] = "".join(alignment.rows[node][i] for i in indices)
        records.append(record)

    table = {
        "family": family,
        "release": release,
        "anchor": "UniProtKB:A3KMH1",
        "method": (
            "Mapped human positions 447–454 and 510–515 to match columns in the release-19 masked "
            "alignment using FamilyAlignment.embedding. Extracted those columns for every leaf. "
            "A gap is an unresolved correspondence in the masked alignment."
        ),
        "walker_a_columns": [i + 1 for i in columns["walker_a"]],
        "walker_b_columns": [i + 1 for i in columns["walker_b"]],
        "leaves": records,
    }
    output = Path(__file__).with_name(f"{family}-walker-motifs.yaml")
    output.write_text(yaml.safe_dump(table, sort_keys=False, allow_unicode=True, width=108))


if __name__ == "__main__":
    main()
