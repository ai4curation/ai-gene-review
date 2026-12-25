"""Catalytic-motif residues across PANTHER family PTHR46448 (release 19.0).

For each leaf of the family tree, reports the residue aligned to human PKDCC
(Q504Y2) K166 (ATP-anchoring lysine), E199 (the glutamate that pairs with it in
the AlphaFold model), D278 (catalytic-loop aspartate, UniProt ACT_SITE) and
D295 (metal-binding aspartate of the D-x-D-D stretch), together with its
subfamily, the branch of the PAINT node PTN001981572 it sits under, and whether
its sequence starts with a hydrophobic segment (first 40 residues, 19-residue
Kyte-Doolittle window >= 1.6). Positions are read through the embedding of each
alignment row in the full-length sequence, never by counting along a row.

Needs `.cache/panther_release/PANTHER19.0.sqlite` (`just fetch-panther-release`).
Run from the repository root:
    uv run python genes/human/PKDCC/PKDCC-bioinformatics/family_conservation.py
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path

import yaml

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease
from feature_map import hydrophobic_segments

HERE = Path(__file__).resolve().parent
FAMILY = "PTHR46448"
PAINT_NODE = "PTN001981572"
POSITIONS = {166: "K", 199: "E", 278: "D", 295: "D"}


def main() -> None:
    release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
    tree = release.tree(FAMILY)
    if tree is None:
        raise ValueError(f"{FAMILY} is missing from the PANTHER release")
    alignment = FamilyAlignment(tree, release.alignment(FAMILY), release.sequences(FAMILY))
    human = tree.find_leaf("UniProtKB:Q504Y2")
    embedding = alignment.embedding(human)
    if embedding is None:
        raise ValueError("human PKDCC row does not embed in its full sequence")
    columns = {pos: col for col, (pos, certain) in enumerate(embedding) if certain and pos in POSITIONS}
    if set(columns) != set(POSITIONS):
        raise ValueError(f"positions not aligned with certainty: {set(POSITIONS) - set(columns)}")

    an_of = {ptn: an for an, ptn in tree.ptn_of.items()}
    paint_an = an_of[PAINT_NODE]
    branch_of: dict[str, str] = {}
    for child in tree.nodes[paint_an].children:
        for leaf in tree.leaves_below(child):
            branch_of[leaf] = tree.ptn_of[child]

    leaves = []
    patterns: Counter[tuple[str, str]] = Counter()
    for leaf in sorted(tree.leaves_below(tree.root), key=lambda an: (tree.subfamily_of.get(an, ""), tree.leaf(an).organism)):
        row = alignment.rows[leaf]
        motif = "".join(row[columns[pos]].upper() for pos in POSITIONS)
        full = alignment.sequence(leaf)
        subfamily = tree.subfamily_of.get(leaf, "")
        info = tree.leaf(leaf)
        leaves.append(
            {
                "leaf": tree.ptn_of[leaf],
                "organism": info.organism,
                "accession": info.accession,
                "subfamily": subfamily,
                "branch_below_paint_node": branch_of.get(leaf, "outside (other root branch)"),
                "length": len(full) if full else None,
                "K166_E199_D278_D295": motif,
                "n_terminal_hydrophobic_segment": bool(full and hydrophobic_segments(full[:40])),
            }
        )
        patterns[(subfamily, motif)] += 1

    doc = {
        "family": FAMILY,
        "panther_release": release.manifest().get("release", "19.0"),
        "reference": "UniProtKB:Q504Y2",
        "reference_positions": {f"{aa}{pos}": columns[pos] + 1 for pos, aa in POSITIONS.items()},
        "leaves_total": len(leaves),
        "leaves_with_KEDD": sum(x["K166_E199_D278_D295"] == "KEDD" for x in leaves),
        "leaves_with_n_terminal_hydrophobic_segment": sum(x["n_terminal_hydrophobic_segment"] for x in leaves),
        "motif_by_subfamily": [
            {"subfamily": sf, "motif": motif, "leaves": n} for (sf, motif), n in sorted(patterns.items())
        ],
        "leaves": leaves,
    }
    (HERE / "family_conservation.yaml").write_text(yaml.safe_dump(doc, sort_keys=False, width=140))
    print(yaml.safe_dump({k: v for k, v in doc.items() if k != "leaves"}, sort_keys=False, width=140))
    for x in leaves:
        print(x["leaf"], x["organism"], x["accession"], x["subfamily"], x["branch_below_paint_node"], x["length"], x["K166_E199_D278_D295"], x["n_terminal_hydrophobic_segment"])


if __name__ == "__main__":
    main()
