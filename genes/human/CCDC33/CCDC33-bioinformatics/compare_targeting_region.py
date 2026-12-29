"""Print the sequence aligned to the C-terminal mouse sequence selected by the review.

Run from the repository root with the local PANTHER 19 release database:
uv run python genes/human/CCDC33/CCDC33-bioinformatics/compare_targeting_region.py
"""
from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    family = "PTHR21623"
    tree = release.tree(family)
    alignment = release.alignment(family)
    leaves = tree.leaves_below(tree.root)
    anchor = next(n for n in leaves if tree.nodes[n].long_id.endswith("UniProtKB=Q3ULW6"))
    window = "RILSLENQL"
    if alignment[anchor].count(window) != 1:
        raise ValueError("The mouse anchor must occur once in the family alignment")
    start = alignment[anchor].index(window)
    print("Leaf | Species and gene identifiers | Subfamily | Aligned mouse C-terminal window")
    for leaf in leaves:
        segment = alignment[leaf][start:start + len(window)]
        print(f"{leaf} | {tree.nodes[leaf].long_id} | {tree.subfamily_of[leaf]} | {segment}")


if __name__ == "__main__":
    main()
