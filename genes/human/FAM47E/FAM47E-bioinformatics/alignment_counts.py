"""Print the PTHR46449 alignment table using the local PANTHER release."""

from ai_gene_review.etl.panther_release import PantherRelease


def main() -> None:
    release = PantherRelease()
    tree = release.tree("PTHR46449")
    alignment = release.alignment("PTHR46449")
    leaves = tree.leaves_below(tree.root)
    human = next(node for node in leaves if tree.leaf(node).accession == "Q6ZV65")
    for node in leaves:
        member = tree.leaf(node)
        pairs = [
            (a, b)
            for a, b in zip(alignment[human], alignment[node], strict=True)
            if a.isalpha() and b.isalpha()
        ]
        identities = sum(a == b for a, b in pairs)
        print(
            f"| {tree.ptn_of[node]} | {member.organism} | {member.accession} | "
            f"{tree.subfamily_of[node]} | {identities} | {len(pairs)} |"
        )


if __name__ == "__main__":
    main()
