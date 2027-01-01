"""Print the members table for PTHR21630-ph-domain.yaml using the local PANTHER 19.0 store.

From the repository root:
    uv run python interpro/panther/PTHR21630/count_ph_domain.py
"""

import yaml

from ai_gene_review.etl.panther_release import PantherRelease, embed_row


def main() -> None:
    family = "PTHR21630"
    release = PantherRelease()
    tree = release.tree(family)
    if tree is None:
        raise ValueError(f"Missing family tree for {family}")
    alignment = release.alignment(family)
    sequences = release.sequences(family)
    leaves = [node for node in tree.nodes if tree.is_leaf(node)]
    (human,) = (node for node in leaves if tree.leaf(node).accession == "Q14D04")
    anchor = alignment[human]
    embedding = embed_row(anchor, sequences[tree.nodes[human].long_id])
    if embedding is None:
        raise ValueError("Human alignment row does not match the release sequence")

    # Canonical UniProt Q14D04, PH domain feature.
    positions = range(716, 820)
    columns = {
        position: column
        for column, (position, certain) in enumerate(embedding)
        if certain and position in positions
    }
    if set(columns) != set(positions):
        raise ValueError("Some PH-domain residues lack a unique aligned position")

    members = []
    for node in leaves:
        leaf = tree.leaf(node)
        row = alignment[node]
        pairs = [(anchor[i], row[i]) for i in columns.values() if row[i] != "-"]
        members.append({
            "accession": leaf.accession,
            "organism": leaf.organism,
            "aligned": len(pairs),
            "identical": sum(query == target for query, target in pairs),
        })
    members.sort(key=lambda member: member["organism"])
    print(yaml.safe_dump({"members": members}, sort_keys=False), end="")


if __name__ == "__main__":
    main()
