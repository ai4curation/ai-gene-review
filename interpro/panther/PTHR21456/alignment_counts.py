"""Print the identity columns of PTHR21456-alignment.md from PANTHER 19.0."""

from ai_gene_review.etl.panther_release import PantherRelease


def identity(reference: str, query: str) -> str:
    paired = [(a, b) for a, b in zip(reference, query, strict=True)
              if a.isalpha() and b.isalpha()]
    return f"{sum(a == b for a, b in paired)}/{len(paired)}"


def main() -> None:
    release = PantherRelease()
    tree = release.tree("PTHR21456")
    aligned = release.alignment("PTHR21456")
    leaves = tree.leaves_below(tree.root)
    by_accession = {tree.leaf(node).accession: node for node in leaves}
    a = aligned[by_accession["Q5T9C2"]]
    b = aligned[by_accession["Q5T8I3"]]
    for node in leaves:
        leaf = tree.leaf(node)
        cells = (tree.ptn_of[node], leaf.organism, leaf.accession, tree.subfamily_of[node],
                 identity(a, aligned[node]), identity(b, aligned[node]))
        print("| " + " | ".join(cells) + " |")


if __name__ == "__main__":
    main()
