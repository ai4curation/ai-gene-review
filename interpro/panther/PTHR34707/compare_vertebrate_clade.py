"""Summarize the PANTHER 19.0 VMAC alignment relative to experimentally localized rat Vmac."""

from pathlib import Path

import yaml

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    family = "PTHR34707"
    release = PantherRelease()
    tree = release.tree(family)
    alignment = release.alignment(family)
    sequences = release.sequences(family)
    rat = tree.an_of["PTN002163045"]
    vertebrate_nodes = set(tree.leaves_below(tree.an_of["PTN002857437"]))
    leaves = []
    for node in tree.leaves_below(tree.root):
        leaf = tree.leaf(node)
        pairs = [
            (a, b)
            for a, b in zip(alignment[rat], alignment[node], strict=True)
            if a not in "-." and b not in "-."
        ]
        leaves.append({
            "organism": leaf.organism,
            "accession": leaf.accession,
            "leaf": tree.ptn_of[node],
            "subfamily": tree.subfamily_of[node],
            "c_terminal_four": sequences[tree.nodes[node].long_id][-4:],
            "paired_columns": len(pairs),
            "identical": sum(a == b for a, b in pairs),
            "in_bony_vertebrate_clade": node in vertebrate_nodes,
        })

    vertebrates = [leaf for leaf in leaves if leaf["in_bony_vertebrate_clade"]]
    assert {leaf["c_terminal_four"] for leaf in vertebrates} == {"GTTV"}
    assert {leaf["subfamily"] for leaf in vertebrates} == {family + ":SF1"}
    gain = tree.leaves_below(tree.an_of["PTN002857436"])
    taxa = [tree.leaf(node).organism for node in gain]
    assert taxa.count("PHYPA") == 2 and taxa.count("TRIV3") == 6
    shortest = min(leaf["paired_columns"] for leaf in vertebrates)
    summary = {
        "release": "19.0",
        "method": (
            "Read the PANTHER release tree and masked alignment. For each leaf, count "
            "jointly occupied columns and exact amino-acid matches with rat Q6QZQ4. "
            "Report the last four residues of each full release sequence. Membership is "
            "descent from the Euteleostomi node PTN002857437."
        ),
        "result": (
            f"PTN002857437 contains {len(vertebrates)} bony vertebrate leaves, all SF1 "
            f"and all ending in GTTV. Each aligns to rat Q6QZQ4 across {shortest} or more "
            "jointly occupied columns. The enclosing PTN002857436 gain also reaches two "
            "Physcomitrium and six Trichomonas leaves."
        ),
        "leaves": leaves,
    }
    output = Path(__file__).with_name(family + "-vertebrate-clade.yaml")
    output.write_text(yaml.safe_dump(summary, sort_keys=False, width=120))


if __name__ == "__main__":
    main()
