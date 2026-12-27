"""List every node of the PTHR46680 PANTHER 19.0 tree with its contents.

Reads the tree from the local release database
(`uv run python -m ai_gene_review.etl.panther_release fetch`). For every internal node
it prints the persistent PTN id, the parent's PTN id, the event (speciation or
duplication), the taxon PANTHER writes on speciation nodes, the number of leaves and
species below it, and how many of those leaves each subfamily holds. Then it lists every
leaf with its species code, UniProt accession and subfamily. The family review quotes
these lines to record the nodes its PAINT change requests and subfamily clades name.

Usage: uv run python interpro/panther/PTHR46680/PTHR46680-bioinformatics/tree_nodes.py
"""

from __future__ import annotations

from collections import Counter

from ai_gene_review.etl.panther_release import PantherRelease

FAMILY = "PTHR11437"


def accession(tree, an: str) -> str:
    for tok in (tree.nodes[an].long_id or "").split("|"):
        if tok.startswith("UniProtKB="):
            return tok.split("=", 1)[1]
    return ""


def species(tree, an: str) -> str:
    return (tree.nodes[an].long_id or "?").split("|")[0]


def main() -> None:
    tree = PantherRelease().tree(FAMILY)

    def ptn(an: str | None) -> str:
        return tree.ptn_of.get(an, an or "-") if an else "-"

    def walk(an: str, depth: int) -> None:
        node = tree.nodes[an]
        if node.children:
            leaves = tree.leaves_below(an)
            subs = Counter(tree.subfamily_of.get(a, "none") for a in leaves)
            spp = {species(tree, a) for a in leaves}
            sub_text = ", ".join(f"{s.split(':')[-1]} {n}" for s, n in sorted(subs.items()))
            print(
                f"{'  ' * depth}{ptn(an)} parent {ptn(node.parent)}: {node.event}"
                f"{' at ' + node.taxon if node.taxon else ''}, {len(leaves)} leaves in "
                f"{len(spp)} species; subfamilies {sub_text}"
            )
            for child in node.children:
                walk(child, depth + 1)

    walk(tree.root, 0)
    print()
    print("Leaves:")
    leaves = [an for an in tree.nodes if not tree.nodes[an].children]
    for an in sorted(leaves, key=lambda a: (tree.subfamily_of.get(a, ""), species(tree, a))):
        print(
            f"{ptn(an)} parent {ptn(tree.nodes[an].parent)}: {species(tree, an)} "
            f"{accession(tree, an)} in {tree.subfamily_of.get(an, 'no subfamily')}"
        )


if __name__ == "__main__":
    main()
